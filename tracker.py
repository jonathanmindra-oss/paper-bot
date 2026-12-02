#!/usr/bin/env python3
"""Coin tracker: tracking only. It never buys, sells or simulates trades.

Every run (the workflow calls it after both trading bots):
  1. Collect coins from a few free sources (see SOURCES below).
  2. Log each new mint once, at first sight, to data_tracker/coins.csv with
     everything we could look up, plus a simple scam filter (pass/fail + reason).
  3. Sample price and liquidity for logged coins at 1h, 6h and 24h after first
     sight, and the highest price seen in the first 6h, in data_tracker/outcomes.csv.
  4. Write data_tracker/REPORT.md comparing outcomes by group.

It only reads and writes data_tracker/ (never data/ or data_early/), uses only the
Python standard library, and treats every lookup as optional: a failure leaves the
fields blank and the run keeps going. Secrets (SOLANATRACKER_KEY, FOMO_SESSION,
COPYTOP_KEY) are only ever put in request headers, never printed or saved.

SOURCES
  copytop     copy.top /v1/trades tape: Solana buys by FOMO traders (non "pf_" handles).
  jup_trend   Jupiter lite-api /tokens/v2/toptrending/1h.
  soltracker  Solana Tracker /tokens/multi/graduating (pump.fun, still on the curve,
              with curve %). Only if SOLANATRACKER_KEY is set; at most every 30 min
              (free plan is 2,500 requests a month).
  jup_recent  Jupiter /tokens/v2/recent (brand-new launches, no curve %). Off unless
              TRACKER_JUP_RECENT=1, because it adds ~30 seconds-old coins every run.
  fomo        FOMO filterTokens (Bonding / Graduated / Trending). Only if FOMO_SESSION
              is set AND tracker_fomo.json is filled in and enabled. At most every 5 min.
"""

import csv
import json
import os
import re
import statistics
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import quote, urlencode
from urllib.request import Request, urlopen

DATA = Path(os.environ.get("TRACKER_DATA", "data_tracker"))
COINS_CSV = DATA / "coins.csv"
OUTCOMES_CSV = DATA / "outcomes.csv"
STATE_JSON = DATA / "state.json"
REPORT_MD = DATA / "REPORT.md"
FOMO_CONFIG = Path(os.environ.get("TRACKER_FOMO_CONFIG", "tracker_fomo.json"))

COPYTOP_API = "https://copy.top/v1"
DEX_API = "https://api.dexscreener.com"
JUP_API = "https://lite-api.jup.ag"
ST_API = "https://data.solanatracker.io"
FOMO_URL = "https://prod-api.fomo.family/proxy/filterTokens"   # the only FOMO URL ever called
USER_AGENT = "paperbot-tracker/1.0 (tracking only; read-only data)"

BUDGET_S = float(os.environ.get("TRACKER_BUDGET_S", 45))         # stop starting new work after this
MAX_NEW_PER_RUN = int(os.environ.get("TRACKER_MAX_NEW", 60))      # new coins logged per run
MAX_PRICE_LOOKUPS = int(os.environ.get("TRACKER_MAX_PRICED", 400))  # outcome samples per run
ST_EVERY_MIN = float(os.environ.get("TRACKER_ST_EVERY_MIN", 30))
FOMO_EVERY_S = 300                 # at most once every 5 minutes
FOMO_BACKOFF_S = 3600              # after unauthorized/blocked, leave FOMO alone for an hour
FOMO_CACHE_S = 15 * 60             # on_fomo uses the last good FOMO lists up to 15 min old
RUG_LIQUIDITY = 1000.0

# Scam filter thresholds
MAX_TOP10_PCT = 30.0
MAX_DEV_PCT = 10.0
MAX_SNIPER_PCT = 20.0
MAX_BUNDLER_PCT = 20.0
MAX_RISK_SCORE = 10.0              # Solana Tracker 0-10; fail only at 10/10 (score still logged)

# Outcome windows: (name, hours, give-up hours)
WINDOWS = (("1h", 1, 3), ("6h", 6, 9), ("24h", 24, 30))

COIN_FIELDS = [
    "time_utc", "sources", "symbol", "name", "mint", "age_min", "mcap_usd", "liquidity_usd",
    "holders", "top10_pct", "dev_pct", "sniper_pct", "bundler_pct", "risk_score",
    "mint_authority", "freeze_authority", "jup_organic_score",
    "buys_5m", "sells_5m", "volume_5m_usd", "buys_1h", "sells_1h", "volume_1h_usd",
    "has_x", "has_telegram", "has_website", "graduated", "trending", "curve_pct",
    "fomo_traders_bought", "fomo_total_usd", "on_fomo", "price_usd", "filter", "filter_reason",
]
OUT_FIELDS = [
    "mint", "symbol", "first_seen_utc", "price_0", "liq_0",
    "price_1h", "liq_1h", "price_6h", "liq_6h", "price_24h", "liq_24h",
    "max_price_6h", "rugged", "rugged_utc", "last_sample_utc", "done", "later_sources",
]
MINT_RE = re.compile(r"^[1-9A-HJ-NP-Za-km-z]{32,44}$")
T0 = time.monotonic()


# ---------------------------------------------------------------- helpers

def log(msg):
    print(f"[tracker] {msg}", flush=True)


def elapsed():
    return time.monotonic() - T0


def over_budget():
    return elapsed() > BUDGET_S


def now_utc():
    fixed = os.environ.get("TRACKER_NOW")   # lets tests freeze the clock
    if fixed:
        return parse_time(fixed)
    return datetime.now(timezone.utc)


def parse_time(v):
    if v in (None, ""):
        return None
    try:
        if isinstance(v, (int, float)) or re.fullmatch(r"\d+(\.\d+)?", str(v)):
            x = float(v)
            if x > 1e14:
                x /= 1e6
            elif x > 1e11:
                x /= 1000
            return datetime.fromtimestamp(x, timezone.utc)
        dt = datetime.fromisoformat(str(v).strip().replace("Z", "+00:00"))
        return dt if dt.tzinfo else dt.replace(tzinfo=timezone.utc)
    except (ValueError, TypeError, OverflowError, OSError):
        return None


def iso(dt):
    return dt.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def num(x):
    try:
        if x is None or x == "" or isinstance(x, bool):
            return None
        return float(x)
    except (TypeError, ValueError):
        return None


def fmt(x, digits=6):
    x = num(x)
    if x is None:
        return ""
    if abs(x) >= 1000 or x == int(x):
        return f"{x:.0f}" if abs(x) >= 1000 else f"{x:g}"
    return f"{x:.{digits}g}"


def yesno(v):
    if v is None:
        return ""
    return "yes" if v else "no"


def http_json(url, params=None, headers=None, body=None, timeout=10):
    """One request, JSON back. Raises on HTTP errors/non-JSON. Never logs headers or body."""
    if params:
        url = url + "?" + urlencode(params, doseq=True)
    h = {"User-Agent": USER_AGENT, "Accept": "application/json"}
    h.update(headers or {})
    data = None
    if body is not None:
        data = json.dumps(body).encode("utf-8")
        h["Content-Type"] = "application/json"
    with urlopen(Request(url, data=data, headers=h, method="POST" if data is not None else "GET"),
                 timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def why(e):
    """Short, secret-free description of a failure (status code or exception type only)."""
    if isinstance(e, HTTPError):
        return f"HTTP {e.code}"
    return type(e).__name__


def read_csv(path):
    try:
        if not path.exists():
            return []
        with open(path, newline="", encoding="utf-8") as f:
            return list(csv.DictReader(f))
    except Exception as e:
        log(f"could not read {path.name} ({why(e)}); starting it fresh")
        return []


def write_csv(path, rows, fields):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    with open(tmp, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        for r in rows:
            w.writerow(r)
    tmp.replace(path)


def load_state():
    try:
        return json.loads(STATE_JSON.read_text()) if STATE_JSON.exists() else {}
    except Exception:
        return {}


def save_state(state):
    DATA.mkdir(parents=True, exist_ok=True)
    tmp = STATE_JSON.with_suffix(".tmp")
    tmp.write_text(json.dumps(state, indent=1, sort_keys=True))
    tmp.replace(STATE_JSON)


def seconds_since(state, key, now):
    t = parse_time(state.get(key))
    return (now - t).total_seconds() if t else 1e12


# ---------------------------------------------------------------- sources
# Each returns {mint: {"sources": set, ...hints}}; every one catches its own errors.

def add(found, mint, source, **hints):
    if not mint or not MINT_RE.match(str(mint)):
        return
    c = found.setdefault(mint, {"sources": set()})
    c["sources"].add(source)
    for k, v in hints.items():
        if v not in (None, "") and c.get(k) in (None, ""):
            c[k] = v


def src_copytop(found, state, fomo_buys):
    """copy.top live tape: the latest 30 buys/sells by tracked traders. Keep Solana buys by
    FOMO traders (handles not starting with pf_, which are pump.fun wallets)."""
    headers = {}
    if os.environ.get("COPYTOP_KEY"):
        headers["Authorization"] = "Bearer " + os.environ["COPYTOP_KEY"]
    params = {"side": "buy", "limit": 30}
    if state.get("copytop_cursor"):
        params["since"] = state["copytop_cursor"]
    try:
        data = http_json(f"{COPYTOP_API}/trades", params, headers=headers)
    except HTTPError as e:
        if e.code == 400 and "since" in params:      # cursor refused: take the latest page
            params.pop("since")
            try:
                data = http_json(f"{COPYTOP_API}/trades", params, headers=headers)
            except Exception as e2:
                log(f"copy.top trades failed ({why(e2)})")
                return False
        else:
            log(f"copy.top trades failed ({why(e)})")
            return False
    except Exception as e:
        log(f"copy.top trades failed ({why(e)})")
        return False
    n = 0
    for t in (data or {}).get("trades") or []:
        try:
            handle = str(t.get("handle") or "")
            if t.get("chain") != "solana" or t.get("side") != "buy" or not handle or handle.startswith("pf_"):
                continue
            mint = t.get("token")
            add(found, mint, "copytop", symbol=t.get("symbol"))
            b = fomo_buys.setdefault(mint, {"traders": set(), "usd": 0.0})
            b["traders"].add(handle)
            b["usd"] += num(t.get("usd")) or 0.0
            n += 1
        except Exception:
            continue
    if data.get("cursor"):
        state["copytop_cursor"] = data["cursor"]
    log(f"copy.top: {n} FOMO-trader Solana buys")
    return True


def src_jup_trending(found):
    try:
        data = http_json(f"{JUP_API}/tokens/v2/toptrending/1h", {"limit": 100})
    except Exception as e:
        log(f"Jupiter toptrending failed ({why(e)})")
        return None, {}
    mints, toks = set(), {}
    for t in data if isinstance(data, list) else []:
        if isinstance(t, dict) and t.get("id"):
            mints.add(t["id"])
            toks[t["id"]] = t
            add(found, t["id"], "jup_trend", symbol=t.get("symbol"))
    log(f"Jupiter toptrending: {len(mints)} coins")
    return mints, toks


def src_jup_recent(found):
    if os.environ.get("TRACKER_JUP_RECENT") != "1":
        return {}
    try:
        data = http_json(f"{JUP_API}/tokens/v2/recent")
    except Exception as e:
        log(f"Jupiter recent failed ({why(e)})")
        return {}
    toks = {}
    for t in data if isinstance(data, list) else []:
        if isinstance(t, dict) and t.get("id") and t.get("launchpad") and not t.get("graduatedAt"):
            toks[t["id"]] = t
            add(found, t["id"], "jup_recent", symbol=t.get("symbol"))
    log(f"Jupiter recent: {len(toks)} launchpad coins still bonding")
    return toks


def st_curve(info):
    """Curve % from a Solana Tracker TokenInfo (pump.fun bonding pool), if present."""
    for p in info.get("pools") or []:
        for k in ("curvePercentage", "curve_percentage", "curve"):
            v = num((p or {}).get(k))
            if v is not None:
                return v
    for k in ("curvePercentage", "curve_percentage"):
        v = num(info.get(k))
        if v is not None:
            return v
    return None


def src_soltracker(found, state, now):
    key = os.environ.get("SOLANATRACKER_KEY")
    if not key:
        return {}
    if seconds_since(state, "st_last_poll", now) < ST_EVERY_MIN * 60:
        return {}
    state["st_last_poll"] = iso(now)
    try:
        data = http_json(f"{ST_API}/tokens/multi/graduating",
                         {"markets": "pumpfun", "minCurve": 40, "minHolders": 20, "limit": 100},
                         headers={"x-api-key": key}, timeout=15)
    except Exception as e:
        log(f"Solana Tracker failed ({why(e)})")
        return {}
    infos = {}
    items = data if isinstance(data, list) else (data or {}).get("tokens") or (data or {}).get("data") or []
    for info in items:
        try:
            mint = ((info or {}).get("token") or {}).get("mint")
            if mint:
                infos[mint] = info
                add(found, mint, "soltracker", symbol=(info.get("token") or {}).get("symbol"))
        except Exception:
            continue
    log(f"Solana Tracker graduating: {len(infos)} coins")
    return infos


# ---------------------------------------------------------------- FOMO (read-only, opt-in)

def load_fomo_config():
    try:
        cfg = json.loads(FOMO_CONFIG.read_text())
    except Exception:
        return None
    if not cfg.get("enabled"):
        return None
    return cfg


def fomo_auth_header(cfg, session):
    mode = str((cfg.get("auth") or {}).get("mode") or "").lower()
    if mode == "cookie":
        return {"Cookie": session}
    if mode == "bearer":
        return {"Authorization": "Bearer " + session}
    if mode == "header":
        name = str((cfg.get("auth") or {}).get("header_name") or "").strip()
        if re.fullmatch(r"[A-Za-z0-9-]{1,64}", name or ""):
            return {name: session}
    return None


def fomo_tokens(obj, depth=0):
    """Walk an unknown JSON response and yield dicts that look like Solana tokens."""
    if depth > 6:
        return
    if isinstance(obj, list):
        for x in obj:
            yield from fomo_tokens(x, depth + 1)
    elif isinstance(obj, dict):
        chain = str(obj.get("chain") or obj.get("network") or "solana").lower()
        for k in ("mint", "address", "tokenAddress", "token_address", "mintAddress", "ca",
                  "contractAddress", "id"):
            v = obj.get(k)
            if isinstance(v, str) and MINT_RE.match(v) and chain in ("solana", "sol"):
                yield v, obj
                return
        for v in obj.values():
            if isinstance(v, (list, dict)):
                yield from fomo_tokens(v, depth + 1)


def fomo_curve_hint(tok):
    for k in ("bondingCurveProgress", "bondingProgress", "bonding_progress", "progress",
              "curveProgress", "bondingCurvePercent"):
        v = num(tok.get(k))
        if v is not None:
            return v * 100 if 0 < v <= 1 and k != "bondingCurvePercent" else v
    return None


def src_fomo(found, state, now):
    """Returns {mint: set(lists)} from a fresh poll, or the cached lists, or None if unknown."""
    session = os.environ.get("FOMO_SESSION")
    cfg = load_fomo_config() if session else None

    def cached():
        if seconds_since(state, "fomo_last_ok", now) <= FOMO_CACHE_S:
            return {m: set(v) for m, v in (state.get("fomo_lists") or {}).items()}
        return None

    if not session or not cfg:
        return None
    headers = fomo_auth_header(cfg, session)
    if not headers:
        log("FOMO: auth.mode not set in tracker_fomo.json; skipping")
        return None
    if seconds_since(state, "fomo_backoff_until", now) < 0:
        log("FOMO: backing off after an earlier refusal; skipping")
        return cached()
    if seconds_since(state, "fomo_last_poll", now) < FOMO_EVERY_S:
        return cached()
    state["fomo_last_poll"] = iso(now)

    lists = {}
    for name in ("bonding", "graduated", "trending"):
        body = ((cfg.get("lists") or {}).get(name) or {}).get("body")
        if not isinstance(body, dict) or not body:
            continue          # payload not filled in yet
        try:
            data = http_json(FOMO_URL, headers=headers, body=body, timeout=10)
        except HTTPError as e:
            log(f"FOMO {name}: refused ({why(e)}); skipping FOMO this run, no retry")
            if e.code in (401, 403, 429, 431):
                state["fomo_backoff_until"] = iso(datetime.fromtimestamp(now.timestamp() + FOMO_BACKOFF_S,
                                                                         timezone.utc))
            return cached()
        except Exception as e:   # includes a Cloudflare HTML challenge (not JSON)
            log(f"FOMO {name}: unusable answer ({why(e)}); skipping FOMO this run, no retry")
            return cached()
        if isinstance(data, dict) and data.get("error"):
            log(f"FOMO {name}: error answer; skipping FOMO this run, no retry")
            state["fomo_backoff_until"] = iso(datetime.fromtimestamp(now.timestamp() + FOMO_BACKOFF_S,
                                                                     timezone.utc))
            return cached()
        n = 0
        for mint, tok in fomo_tokens(data):
            lists.setdefault(mint, set()).add(name)
            add(found, mint, "fomo", symbol=tok.get("symbol") or tok.get("ticker"),
                fomo_curve=fomo_curve_hint(tok))
            n += 1
        log(f"FOMO {name}: {n} coins")
    if lists:
        state["fomo_last_ok"] = iso(now)
        state["fomo_lists"] = {m: sorted(v) for m, v in lists.items()}
        return lists
    return cached()


# ---------------------------------------------------------------- lookups

def jup_lookup(mints):
    """Jupiter /tokens/v2/search, 100 mints per call, ~0.5 req/s keyless."""
    out = {}
    mints = list(dict.fromkeys(mints))
    for i in range(0, len(mints), 100):
        if over_budget():
            break
        time.sleep(2)   # keyless cap is ~0.5 req/s; also spaces it from the trending call
        chunk = mints[i:i + 100]
        try:
            try:
                data = http_json(f"{JUP_API}/tokens/v2/search", {"query": ",".join(chunk)})
            except HTTPError as e:
                if e.code != 429:
                    raise
                log("Jupiter search got HTTP 429; retrying once in 5s")
                time.sleep(5)
                data = http_json(f"{JUP_API}/tokens/v2/search", {"query": ",".join(chunk)})
        except Exception as e:
            log(f"Jupiter search failed ({why(e)})")
            continue
        for t in data if isinstance(data, list) else []:
            if isinstance(t, dict) and t.get("id") in chunk:
                out[t["id"]] = t
    return out


def dex_lookup(mints):
    """DEX Screener best-liquidity pair per mint (30 per call), plus summed socials."""
    out = {}
    mints = sorted(set(mints))
    for i in range(0, len(mints), 30):
        if over_budget():
            break
        chunk = mints[i:i + 30]
        try:
            pairs = http_json(f"{DEX_API}/tokens/v1/solana/{quote(','.join(chunk), safe=',')}")
        except Exception as e:
            log(f"DEX Screener failed ({why(e)})")
            continue
        if isinstance(pairs, dict):
            pairs = pairs.get("pairs") or []
        for p in pairs or []:
            try:
                mint = (p.get("baseToken") or {}).get("address")
                if mint not in chunk:
                    continue
                liq = num((p.get("liquidity") or {}).get("usd"))
                cur = out.get(mint)
                created = num(p.get("pairCreatedAt"))
                if cur is None or (liq or 0) > (cur["liq"] or 0):
                    keep_created = cur["created"] if cur else None
                    out[mint] = dict(pair=p, liq=liq, price=num(p.get("priceUsd")),
                                     created=min(x for x in (created, keep_created) if x) if (created or keep_created) else None)
                elif created:
                    cur["created"] = min(created, cur["created"] or created)
            except Exception:
                continue
    return out


# ---------------------------------------------------------------- building a coin row

def socials(jup, dex, st):
    x = tg = web = None
    if jup is not None:
        x, tg, web = bool(jup.get("twitter")), bool(jup.get("telegram")), bool(jup.get("website"))
    if dex is not None:
        info = (dex.get("pair") or {}).get("info") or {}
        types = {str((s or {}).get("type") or "").lower() for s in info.get("socials") or []}
        x = bool(x) or "twitter" in types or "x" in types
        tg = bool(tg) or "telegram" in types
        web = bool(web) or bool(info.get("websites"))
    if st is not None:
        tok = st.get("token") or {}
        ss = tok.get("strictSocials") or {}
        x = bool(x) or bool(ss.get("twitter") or tok.get("twitter"))
        tg = bool(tg) or bool(ss.get("telegram") or tok.get("telegram"))
        web = bool(web) or bool(ss.get("website") or tok.get("website"))
    return x, tg, web


def scam_filter(row):
    fails, unknown = [], []

    def check(field, label, limit, fmt_pct=True):
        v = num(row.get(field))
        if v is None:
            unknown.append(label)
        elif v > limit if fmt_pct else v >= limit:
            fails.append(f"{label} {v:.0f}{'%' if fmt_pct else '/10'}")

    for field, label in (("mint_authority", "mint authority"), ("freeze_authority", "freeze authority")):
        if row.get(field) == "on":
            fails.append(f"{label} on")
        elif row.get(field) != "off":
            unknown.append(label)
    check("top10_pct", "top10", MAX_TOP10_PCT)
    check("dev_pct", "dev", MAX_DEV_PCT)
    check("sniper_pct", "snipers", MAX_SNIPER_PCT)
    check("bundler_pct", "bundlers", MAX_BUNDLER_PCT)
    check("risk_score", "risk", MAX_RISK_SCORE, fmt_pct=False)
    reason = "; ".join(fails) if fails else "ok"
    if unknown:
        reason += " (unknown: " + ", ".join(unknown) + ")"
    return ("fail" if fails else "pass"), reason


def build_row(mint, c, now, jup, dex, st, trending_set, fomo_lists, fomo_buys, copytop_ok):
    row = {k: "" for k in COIN_FIELDS}
    row.update(time_utc=iso(now), mint=mint, sources="+".join(sorted(c["sources"])))
    pair = (dex or {}).get("pair") or {}
    st_tok = (st or {}).get("token") or {}
    st_risk = (st or {}).get("risk") or {}
    st_pool = ((st or {}).get("pools") or [{}])[0] or {}
    audit = (jup or {}).get("audit") or {}

    row["symbol"] = (jup or {}).get("symbol") or (pair.get("baseToken") or {}).get("symbol") \
        or st_tok.get("symbol") or c.get("symbol") or ""
    row["name"] = (jup or {}).get("name") or (pair.get("baseToken") or {}).get("name") or st_tok.get("name") or ""

    born = [parse_time(((jup or {}).get("firstPool") or {}).get("createdAt")),
            parse_time((jup or {}).get("createdAt")),
            parse_time((dex or {}).get("created")),
            parse_time((st_tok.get("creation") or {}).get("created_time"))]
    born = [b for b in born if b]
    if born:
        row["age_min"] = fmt(max(0.0, (now - min(born)).total_seconds() / 60), 4)

    def first(*vals):
        for v in vals:
            if num(v) is not None:
                return num(v)
        return None

    price = first((jup or {}).get("usdPrice"), (dex or {}).get("price"), (st_pool.get("price") or {}).get("usd"))
    liq = first((jup or {}).get("liquidity"), (dex or {}).get("liq"), (st_pool.get("liquidity") or {}).get("usd"))
    row["price_usd"] = fmt(price, 8)
    row["mcap_usd"] = fmt(first((jup or {}).get("mcap"), pair.get("marketCap"), pair.get("fdv"),
                                (st_pool.get("marketCap") or {}).get("usd")))
    row["liquidity_usd"] = fmt(liq)
    row["holders"] = fmt(first((jup or {}).get("holderCount"), (st or {}).get("holders")))
    row["top10_pct"] = fmt(first(audit.get("topHoldersPercentage"), st_risk.get("top10")), 4)
    row["dev_pct"] = fmt(first(audit.get("devBalancePercentage"), (st_risk.get("dev") or {}).get("percentage")), 4)
    row["sniper_pct"] = fmt((st_risk.get("snipers") or {}).get("totalPercentage"), 4)
    row["bundler_pct"] = fmt((st_risk.get("bundlers") or {}).get("totalPercentage"), 4)
    row["risk_score"] = fmt(st_risk.get("score"), 3)

    sec = st_pool.get("security") or {}
    for field, jkey, skey in (("mint_authority", "mintAuthorityDisabled", "mintAuthority"),
                              ("freeze_authority", "freezeAuthorityDisabled", "freezeAuthority")):
        if isinstance(audit.get(jkey), bool):
            row[field] = "off" if audit[jkey] else "on"
        elif st is not None and skey in sec:
            row[field] = "on" if sec.get(skey) else "off"
    row["jup_organic_score"] = fmt((jup or {}).get("organicScore"), 4)

    for win, jkey, dkey in (("5m", "stats5m", "m5"), ("1h", "stats1h", "h1")):
        s = (jup or {}).get(jkey)
        tx = (pair.get("txns") or {}).get(dkey) or {}
        vol = (pair.get("volume") or {}).get(dkey)
        if isinstance(s, dict):
            row[f"buys_{win}"] = fmt(s.get("numBuys") or 0)
            row[f"sells_{win}"] = fmt(s.get("numSells") or 0)
            row[f"volume_{win}_usd"] = fmt((num(s.get("buyVolume")) or 0) + (num(s.get("sellVolume")) or 0))
        elif tx or vol is not None:
            row[f"buys_{win}"] = fmt(tx.get("buys"))
            row[f"sells_{win}"] = fmt(tx.get("sells"))
            row[f"volume_{win}_usd"] = fmt(vol)

    if jup is not None or dex is not None or st is not None:
        x, tg, web = socials(jup, dex, st)
        row.update(has_x=yesno(x), has_telegram=yesno(tg), has_website=yesno(web))

    # graduated: Jupiter graduatedAt, or no launchpad at all (never had a curve) = yes;
    # launchpad without graduatedAt = no (still bonding). Else DEX Screener / Solana Tracker market.
    curve = st_curve(st) if st else None
    if jup is not None:
        row["graduated"] = "yes" if (jup.get("graduatedAt") or not jup.get("launchpad")) else "no"
    elif pair:
        row["graduated"] = "no" if pair.get("dexId") == "pumpfun" else "yes"
    elif st is not None:
        row["graduated"] = "no" if str(st_pool.get("market") or "") == "pumpfun" else ("yes" if st_pool else "")
    if curve is None and c.get("fomo_curve") is not None:
        curve = c["fomo_curve"]
    row["curve_pct"] = fmt(curve, 4)

    if trending_set is not None:
        row["trending"] = yesno(mint in trending_set)
    if copytop_ok:
        b = fomo_buys.get(mint)
        row["fomo_traders_bought"] = str(len(b["traders"])) if b else "0"
        row["fomo_total_usd"] = fmt(b["usd"]) if b else "0"
    if fomo_lists is not None:
        row["on_fomo"] = "+".join(sorted(fomo_lists.get(mint, []))) or "no"

    row["filter"], row["filter_reason"] = scam_filter(row)
    return row


# ---------------------------------------------------------------- outcomes

def sample_outcomes(outcomes, now):
    """Price/liquidity samples for coins still inside their 24h (30h give-up) window."""
    active = []
    for o in outcomes:
        if o.get("done") == "yes":
            continue
        t0 = parse_time(o.get("first_seen_utc"))
        if not t0:
            o["done"] = "yes"
            continue
        hours = (now - t0).total_seconds() / 3600
        if hours > WINDOWS[-1][2]:
            o["done"] = "yes"
            continue
        due = any(hours >= h and not o.get(f"price_{w}") and hours <= give for w, h, give in WINDOWS)
        if hours <= 6 or due:
            active.append((0 if due else 1, hours, o))
    active.sort(key=lambda x: (x[0], x[1]))
    active = active[:MAX_PRICE_LOOKUPS]
    if not active or over_budget():
        return 0
    mints = [o["mint"] for _, _, o in active]
    jup = jup_lookup(mints)
    missing = [m for m in mints if num((jup.get(m) or {}).get("usdPrice")) is None]
    dex = dex_lookup(missing) if missing else {}
    n = 0
    for _, hours, o in active:
        m = o["mint"]
        price = num((jup.get(m) or {}).get("usdPrice"))
        liq = num((jup.get(m) or {}).get("liquidity"))
        if price is None and m in dex:
            price, liq = dex[m]["price"], dex[m]["liq"]
        elif liq is None and m in dex:
            liq = dex[m]["liq"]
        if price is None and liq is None:
            continue
        n += 1
        o["last_sample_utc"] = iso(now)
        if liq is not None and liq < RUG_LIQUIDITY and o.get("rugged") != "yes":
            o["rugged"], o["rugged_utc"] = "yes", iso(now)
        if hours <= 6 and price is not None:
            o["max_price_6h"] = fmt(max(price, num(o.get("max_price_6h")) or 0), 8)
        for w, h, give in WINDOWS:
            if hours >= h and hours <= give and not o.get(f"price_{w}") and price is not None:
                o[f"price_{w}"] = fmt(price, 8)
                o[f"liq_{w}"] = fmt(liq)
        if o.get("price_24h"):
            o["done"] = "yes"
    return n


# ---------------------------------------------------------------- report

def change(o, w):
    p0, p = num(o.get("price_0")), num(o.get(f"price_{w}"))
    if not p0 or p is None:
        return None
    return p / p0 - 1


def stats(vals):
    vals = [v for v in vals if v is not None]
    if not vals:
        return "-", "-"
    return f"{statistics.mean(vals):+.0%}", f"{statistics.median(vals):+.0%}"


def group_table(title, key_fn, coins, outs, now):
    groups = {}
    for c in coins:
        for g in key_fn(c):
            groups.setdefault(g or "(blank)", []).append(c)
    lines = [f"### By {title}", "",
             "| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |",
             "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for g in sorted(groups):
        rows = groups[g]
        o_rows = [outs[c["mint"]] for c in rows if c["mint"] in outs]
        cells = [g, str(len(rows))]
        for w in ("1h", "6h", "24h"):
            ch = [change(o, w) for o in o_rows]
            ch = [x for x in ch if x is not None]
            a, m = stats(ch)
            cells += [str(len(ch)), a, m]
        aged = [o for o in o_rows if (parse_time(o.get("first_seen_utc")) or now) <= now
                and (now - parse_time(o["first_seen_utc"])).total_seconds() >= 3600]
        rug = sum(1 for o in aged if o.get("rugged") == "yes")
        cells.append(f"{rug / len(aged):.0%} of {len(aged)}" if aged else "-")
        six = [o for o in o_rows if (now - (parse_time(o.get("first_seen_utc")) or now)).total_seconds() >= 6 * 3600]
        gains = [num(o.get("max_price_6h")) / num(o["price_0"]) - 1 for o in six
                 if num(o.get("max_price_6h")) and num(o.get("price_0"))]
        cells.append(stats(gains)[0])
        lines.append("| " + " | ".join(cells) + " |")
    return lines + [""]


def build_report(coins, outs, now):
    lines = ["# Coin tracker", "",
             f"Updated {now.strftime('%Y-%m-%d %H:%M')} UTC. Tracking only: no trades, real or paper.", "",
             f"- Coins logged: {len(coins)} (each once, at first sight)",
             f"- Scam filter: {sum(1 for c in coins if c.get('filter') == 'pass')} pass, "
             f"{sum(1 for c in coins if c.get('filter') == 'fail')} fail",
             "",
             "Change = price at 1h / 6h / 24h after first sight vs the price at first sight. "
             f"Rugged = liquidity under ${RUG_LIQUIDITY:,.0f} at any sample (share of coins at least 1h old). "
             "6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). "
             "A coin seen by several sources counts in each.", "",
             f"Filter fails on: mint or freeze authority on, top 10 holders > {MAX_TOP10_PCT:.0f}%, dev > "
             f"{MAX_DEV_PCT:.0f}%, snipers > {MAX_SNIPER_PCT:.0f}%, bundlers > {MAX_BUNDLER_PCT:.0f}%, "
             f"Solana Tracker risk >= {MAX_RISK_SCORE:.0f}/10. Missing data never fails a coin.", ""]
    lines += group_table("source", lambda c: (c.get("sources") or "").split("+"), coins, outs, now)
    lines += group_table("on_fomo", lambda c: [c.get("on_fomo") or "(unknown)"], coins, outs, now)
    lines += group_table("filter", lambda c: [c.get("filter")], coins, outs, now)
    lines += group_table("graduated (yes) vs bonding (no)", lambda c: [c.get("graduated")], coins, outs, now)
    lines += group_table("Jupiter trending at first sight", lambda c: [c.get("trending")], coins, outs, now)
    REPORT_MD.write_text("\n".join(lines))


# ---------------------------------------------------------------- main

def run():
    now = now_utc()
    DATA.mkdir(parents=True, exist_ok=True)
    state = load_state()
    coins = read_csv(COINS_CSV)
    outcomes = read_csv(OUTCOMES_CSV)
    seen = {c.get("mint") for c in coins}
    outs = {o.get("mint"): o for o in outcomes}

    found, fomo_buys = {}, {}
    copytop_ok = trending_set = fomo_lists = None
    trend_toks, recent_toks, st_infos = {}, {}, {}
    steps = [
        ("copy.top", lambda: src_copytop(found, state, fomo_buys)),
        ("FOMO", lambda: src_fomo(found, state, now)),
        ("Solana Tracker", lambda: src_soltracker(found, state, now)),
        ("Jupiter trending", lambda: src_jup_trending(found)),
        ("Jupiter recent", lambda: src_jup_recent(found)),
    ]
    for name, fn in steps:
        try:
            r = fn()
        except Exception as e:     # belt and braces: one source can never stop the others
            log(f"{name} crashed ({why(e)}); skipped")
            r = None
        if name == "copy.top":
            copytop_ok = bool(r)
        elif name == "FOMO":
            fomo_lists = r
        elif name == "Solana Tracker":
            st_infos = r or {}
        elif name == "Jupiter trending":
            trending_set, trend_toks = r if r else (None, {})
        elif name == "Jupiter recent":
            recent_toks = r or {}

    # coins already logged: just note any new source in outcomes.later_sources
    first_sources = {x.get("mint"): x.get("sources") or "" for x in coins}
    for m, c in found.items():
        if m in seen and m in outs:
            have = set(filter(None, (outs[m].get("later_sources") or "").split("+")))
            first = set(first_sources.get(m, "").split("+"))
            new = c["sources"] - first - have
            if new:
                outs[m]["later_sources"] = "+".join(sorted(have | new))

    priority = {"copytop": 0, "fomo": 1, "soltracker": 2, "jup_trend": 3, "jup_recent": 4}
    new = sorted((m for m in found if m not in seen),
                 key=lambda m: min(priority.get(s, 9) for s in found[m]["sources"]))
    skipped = max(0, len(new) - MAX_NEW_PER_RUN)
    new = new[:MAX_NEW_PER_RUN]

    added = 0
    if new and not over_budget():
        need_jup = [m for m in new if m not in trend_toks and m not in recent_toks]
        jup = dict(trend_toks)
        jup.update(recent_toks)
        try:
            jup.update(jup_lookup(need_jup))
        except Exception as e:
            log(f"Jupiter lookup crashed ({why(e)})")
        try:
            dex = dex_lookup(new)
        except Exception as e:
            log(f"DEX Screener lookup crashed ({why(e)})")
            dex = {}
        for m in new:
            try:
                row = build_row(m, found[m], now, jup.get(m), dex.get(m), st_infos.get(m),
                                trending_set, fomo_lists, fomo_buys, copytop_ok)
            except Exception as e:
                log(f"could not build row for {m[:6]}… ({why(e)}); skipped this run")
                continue
            coins.append(row)
            seen.add(m)
            added += 1
            o = {k: "" for k in OUT_FIELDS}
            o.update(mint=m, symbol=row["symbol"], first_seen_utc=row["time_utc"],
                     price_0=row["price_usd"], liq_0=row["liquidity_usd"],
                     max_price_6h=row["price_usd"], done="no")
            lq = num(row["liquidity_usd"])
            if lq is not None and lq < RUG_LIQUIDITY:
                o["rugged"], o["rugged_utc"] = "yes", row["time_utc"]
            if not row["price_usd"]:
                o["done"] = "yes"     # no price at first sight: nothing to compare against
            outcomes.append(o)
            outs[m] = o

    sampled = 0
    try:
        sampled = sample_outcomes([o for o in outcomes if o.get("first_seen_utc") != iso(now)], now)
    except Exception as e:
        log(f"outcome sampling crashed ({why(e)})")

    write_csv(COINS_CSV, coins, COIN_FIELDS)
    write_csv(OUTCOMES_CSV, outcomes, OUT_FIELDS)
    save_state(state)
    try:
        build_report(coins, outs, now)
    except Exception as e:
        log(f"report failed ({why(e)})")
    log(f"done in {elapsed():.1f}s: {added} new coins logged"
        + (f" ({skipped} more waiting for the next run)" if skipped else "")
        + f", {sampled} outcome samples, {len(coins)} coins total")


if __name__ == "__main__":
    try:
        run()
    except Exception as e:
        log(f"tracker failed ({why(e)}); the trading bots are unaffected")
    sys.exit(0)
