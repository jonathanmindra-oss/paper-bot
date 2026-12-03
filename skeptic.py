#!/usr/bin/env python3
"""Skeptic: one last check before any paper bot buys a meme coin. Fake money only.

The meme bots (paperbot.py main + quick, doubler.py) call check() right before a
paper buy, after their own buy rules have already passed. It never buys, sells or
touches a wallet; it only reads public data and writes data_skeptic/.

Block rules (each threshold is a named constant below):
  bundlers  Bundler wallets hold more than BUNDLER_MAX_PCT % of supply.
  botted    Few wallets doing many buys: in the last TRADES_LIMIT trades,
            unique buyer wallets / buys < BOT_MIN_UNIQUE_RATIO (needs BOT_MIN_BUYS buys).
  uniform   Buy sizes too alike: coefficient of variation (stdev / mean) of buy
            sizes in SOL < UNIFORM_MAX_CV, or UNIFORM_MAX_SAME_SHARE+ of buys are the
            same size (3 significant digits). Needs UNIFORM_MIN_BUYS buys.
  dev_rugs  The creator wallet launched coins that graduated and then lost their
            liquidity: at least DEV_MIN_RUGS of them AND at least DEV_MIN_RUG_SHARE
            of its earlier coins (older than DEV_RUG_MIN_AGE_H hours). The share's
            denominator is every earlier coin at least that old, not only graduated
            ones. See dev_rug_stats().

Mode: SKEPTIC_MODE is "watch" (default) or "block". In watch mode a rule hit is
logged as decision=would_block and the buy is still allowed, so the bots do not
write a skeptic skip. In block mode a rule hit actually blocks the buy. Switch
the constant (or the SKEPTIC_MODE env var) to "block" after the watch period.

Data: Solana Tracker Data API (SOLANATRACKER_KEY, free plan 2,500 requests/month,
3/sec, shared with tracker.py). 3 calls per check (4 if the token response has no
bundler summary), at most MAX_CALLS_PER_DAY a day, cached in data_skeptic/cache.json.

Fail open: if the key is missing, the daily budget is used up, or a lookup fails,
the buy is allowed (FAIL_OPEN = True) and logged as "no data (<reason>)". check()
never raises. Every check is a row in data_skeptic/checks.csv (decision allow,
allow-no-data, would_block, or block).

  python3 skeptic.py --update-outcomes   on every workflow run, fill price_1h /
                                         price_6h, and while a check is under 6h
                                         old, sample the current DEX Screener
                                         price to track the 6h max and whether
                                         -40% happened before +3% (hit_stop40_first).

Secrets only come from the environment and only go into request headers; they are
never printed or saved. Standard library only.
"""

import csv
import json
import os
import statistics
import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import quote, urlencode
from urllib.request import Request, urlopen

# --------------------------------------------------------------------------
# Settings
# --------------------------------------------------------------------------

FAIL_OPEN = True                 # True: missing data allows the buy. False: missing data blocks it.
SKEPTIC_MODE = "watch"           # "watch": log would_block, still allow. "block": actually block.

BUNDLER_MAX_PCT = 5.0            # block if bundlers hold more than 5% of supply

BOT_MIN_BUYS = 20                # need this many buys before judging "botted"
BOT_MIN_UNIQUE_RATIO = 0.35      # block if unique buyers / buys < 0.35 (avg ~3+ buys per wallet)

UNIFORM_MIN_BUYS = 20            # need this many buys before judging sizes
UNIFORM_MAX_CV = 0.20            # block if stdev/mean of buy sizes < 0.20
UNIFORM_MAX_SAME_SHARE = 0.50    # ...or if half or more of buys are the exact same size

DEV_MIN_RUGS = 3                 # block if the dev has 3+ earlier rugged coins...
DEV_MIN_RUG_SHARE = 0.50         # ...and they are at least half of its earlier coins
DEV_RUG_MIN_AGE_H = 1.0          # only judge earlier coins at least 1 hour old
                                 # (this is also the share denominator)
DEV_RUG_MAX_LIQ_USD = 1_000.0    # graduated + best pool now under $1k liquidity = rugged

TRADES_LIMIT = 200               # recent trades read per check (one request)
DEPLOYER_LIMIT = 100             # earlier coins read per dev (one request)
MAX_CALLS_PER_DAY = 35           # Solana Tracker calls per UTC day (~1,050/month; tracker uses ~1,300)
HTTP_TIMEOUT_S = 8               # per request
CHECK_BUDGET_S = 20              # stop starting new lookups after this many seconds per check
RATE_LIMIT_BACKOFF_MIN = 60      # after a 429, skip Solana Tracker for an hour
CACHE_BLOCK_H = 6                # reuse a block for the same coin for 6 hours
CACHE_ALLOW_MIN = 10             # reuse an allow for 10 minutes (e.g. main and quick in one run)
CACHE_DEV_H = 6                  # reuse a dev's history for 6 hours

WIN_THRESHOLD = 0.03             # "would have won" at 1h/6h, and the +3% print for hit_stop40_first
STOP40 = 0.40                    # same as the bots' stop loss: -40%
PATH_HOURS = 6.0                 # sample current price every run until this many hours after the check
FOLLOWUPS = (("1h", 1, 3), ("6h", 6, 9))   # snapshot columns, from hour, give-up hour

ROOT = Path(__file__).resolve().parent
DATA = Path(os.environ.get("SKEPTIC_DATA") or ROOT / "data_skeptic")
CHECKS = DATA / "checks.csv"
STATE = DATA / "state.json"
CACHE = DATA / "cache.json"
ST_API = "https://data.solanatracker.io"
DEX_API = os.environ.get("DEX_API", "https://api.dexscreener.com")
USER_AGENT = "paperbot-skeptic/1.0 (paper trading; read-only data)"

CHECK_FIELDS = [
    "time_utc", "bot", "mint", "symbol", "price", "mcap", "decision", "rules", "reasons",
    "bundler_pct", "buys", "unique_buyers", "unique_ratio", "buy_cv", "same_size_share",
    "dev_wallet", "dev_coins", "dev_rugs", "sniper_pct", "insider_pct", "api_calls", "cached",
    "price_1h", "chg_1h", "result_1h", "price_6h", "chg_6h", "result_6h",
    "max_price_6h", "max_chg_6h", "max_price_utc",
    "min_price_6h", "min_chg_6h", "min_price_utc",
    "win_utc", "stop40_utc", "hit_stop40_first", "path_done", "mode",
]


class NoData(Exception):
    """A lookup we needed didn't come back (no key, budget, HTTP error, bad shape)."""


# --------------------------------------------------------------------------
# Helpers
# --------------------------------------------------------------------------

def log(msg):
    print(f"[skeptic] {msg}", flush=True)


def utcnow():
    fixed = os.environ.get("SKEPTIC_NOW")
    if fixed:
        return parse_time(fixed)
    return datetime.now(timezone.utc)


def parse_time(text):
    if text in (None, ""):
        return None
    try:
        dt = datetime.fromisoformat(str(text).strip().replace("Z", "+00:00"))
        return dt if dt.tzinfo else dt.replace(tzinfo=timezone.utc)
    except (ValueError, TypeError):
        return None


def iso(dt):
    return dt.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def num(x):
    try:
        if x is None or x == "" or isinstance(x, bool):
            return None
        v = float(x)
        return v if v == v else None   # drop NaN
    except (TypeError, ValueError):
        return None


def fmt(x, spec=".4g"):
    return "" if x is None else format(x, spec)


def read_json(path, default):
    try:
        v = json.loads(Path(path).read_text())
        return v if isinstance(v, type(default)) else default
    except Exception:
        return default


def write_json(path, obj):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(obj, indent=1))
    tmp.replace(path)


def read_csv(path):
    if not Path(path).exists():
        return []
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def write_csv(path, rows, fields):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    with open(tmp, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        for r in rows:
            w.writerow(r)
    tmp.replace(path)


def append_check(row):
    DATA.mkdir(parents=True, exist_ok=True)
    new = not CHECKS.exists()
    with open(CHECKS, "a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=CHECK_FIELDS, extrasaction="ignore")
        if new:
            w.writeheader()
        w.writerow(row)


def http_json(url, params=None, headers=None, timeout=HTTP_TIMEOUT_S):
    """One GET, no retries (retries would spend the monthly API budget)."""
    if params:
        url = url + "?" + urlencode(params)
    h = {"User-Agent": USER_AGENT, "Accept": "application/json"}
    h.update(headers or {})
    with urlopen(Request(url, headers=h), timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


# --------------------------------------------------------------------------
# Solana Tracker client with a daily budget
# --------------------------------------------------------------------------

class STClient:
    def __init__(self, state, now, deadline):
        self.state = state
        self.now = now
        self.deadline = deadline
        self.calls = 0

    def get(self, path, params=None):
        key = os.environ.get("SOLANATRACKER_KEY")
        if not key:
            raise NoData("SOLANATRACKER_KEY not set")
        backoff = parse_time(self.state.get("backoff_until"))
        if backoff and self.now < backoff:
            raise NoData("Solana Tracker rate-limited, backing off")
        day = self.now.strftime("%Y-%m-%d")
        if self.state.get("day") != day:
            self.state["day"], self.state["calls"] = day, 0
        if int(self.state.get("calls") or 0) >= MAX_CALLS_PER_DAY:
            raise NoData(f"daily API budget of {MAX_CALLS_PER_DAY} calls used")
        left = self.deadline - time.monotonic()
        if left < 2:
            raise NoData("out of time for lookups")
        self.state["calls"] = int(self.state.get("calls") or 0) + 1
        self.state["month_calls"] = int(self.state.get("month_calls") or 0) + 1 \
            if self.state.get("month") == self.now.strftime("%Y-%m") else 1
        self.state["month"] = self.now.strftime("%Y-%m")
        self.calls += 1
        try:
            return http_json(ST_API + path, params, headers={"x-api-key": key},
                             timeout=min(HTTP_TIMEOUT_S, left))
        except HTTPError as e:
            if e.code == 429:
                self.state["backoff_until"] = iso(self.now + timedelta(minutes=RATE_LIMIT_BACKOFF_MIN))
            raise NoData(f"Solana Tracker HTTP {e.code} on {path.split('/')[1]}")
        except Exception as e:
            raise NoData(f"Solana Tracker {type(e).__name__} on {path.split('/')[1]}")


# --------------------------------------------------------------------------
# The four rules (pure functions on API responses, so they are easy to test)
# --------------------------------------------------------------------------

def bundler_pct_from_info(info):
    """Current % of supply held by bundlers from GET /tokens/{mint}, or None if absent."""
    risk = (info or {}).get("risk") or {}
    b = risk.get("bundlers")
    if isinstance(b, dict):
        for k in ("totalPercentage", "percentage"):
            v = num(b.get(k))
            if v is not None:
                return v
    return None


def bundler_pct_from_bundlers(resp):
    """% from GET /tokens/{mint}/bundlers."""
    if not isinstance(resp, dict):
        return None
    for k in ("percentage", "totalPercentage"):
        v = num(resp.get(k))
        if v is not None:
            return v
    if num(resp.get("total")) == 0:
        return 0.0
    return None


def creator_from_info(info):
    tok = (info or {}).get("token") or {}
    c = (tok.get("creation") or {}).get("creator") or tok.get("creator")
    if c:
        return str(c)
    for p in (info or {}).get("pools") or []:
        if (p or {}).get("deployer") and "pump" in str(p.get("market") or ""):
            return str(p["deployer"])
    return None


def risk_pct(info, key):
    v = ((info or {}).get("risk") or {}).get(key)
    if isinstance(v, dict):
        return num(v.get("totalPercentage") if v.get("totalPercentage") is not None else v.get("percentage"))
    return num(v)


def buys_from_trades(resp):
    """[(wallet, size_sol)] for buys in a GET /v2/trades/{mint} page."""
    trades = resp.get("trades") if isinstance(resp, dict) else resp
    out = []
    for t in trades or []:
        if not isinstance(t, dict) or str(t.get("type") or "").lower() != "buy":
            continue
        wallet = t.get("owner") or t.get("wallet")
        size = num(t.get("volumeSol"))
        if size is None:
            usd, sol_px = num(t.get("volumeUsd")), num(t.get("solPriceUsd"))
            size = usd / sol_px if usd is not None and sol_px else usd
        out.append((wallet, size))
    return out


def botted_stats(buys):
    """(n_buys, unique_wallets, ratio). ratio None if no buys."""
    n = len(buys)
    uniq = len({w for w, _ in buys if w})
    return n, uniq, (uniq / n if n else None)


def uniform_stats(buys):
    """(cv, same_share) of buy sizes in SOL; None when there are too few sizes."""
    sizes = [s for _, s in buys if s is not None and s > 0]
    if len(sizes) < 2:
        return None, None
    mean = statistics.fmean(sizes)
    cv = statistics.pstdev(sizes) / mean if mean else None
    rounded = {}
    for s in sizes:
        k = float(f"{s:.3g}")
        rounded[k] = rounded.get(k, 0) + 1
    same = max(rounded.values()) / len(sizes)
    return cv, same


def deployer_items(resp):
    if isinstance(resp, list):
        return resp
    if isinstance(resp, dict):
        for k in ("data", "tokens", "items"):
            if isinstance(resp.get(k), list):
                return resp[k]
    return []


def dev_rug_stats(resp, current_mint, now):
    """(earlier_coins, rugged) for a GET /deployer/{wallet} page.

    One row per coin (the API can list a coin once per pool; we keep its best
    liquidity and whether any row says it graduated). Only coins at least
    DEV_RUG_MIN_AGE_H hours old count, and that same set is the share
    denominator (not only graduated coins).

    A coin counts as rugged only if it graduated and its best pool now has
    under DEV_RUG_MAX_LIQ_USD of liquidity. Coins that never graduated, or
    that merely stayed small, do not count.
    """
    coins = {}
    for t in deployer_items(resp):
        if not isinstance(t, dict):
            continue
        tok = t.get("token") if isinstance(t.get("token"), dict) else t   # format=full shape too
        mint = tok.get("mint")
        if not mint or mint == current_mint:
            continue
        created = num(t.get("createdAt")) or num((tok.get("creation") or {}).get("created_time"))
        if created is None:
            created = num((t.get("tokenDetails") or {}).get("time"))
        if created is not None and created < 1e12:
            created *= 1000      # seconds -> ms
        c = coins.setdefault(mint, {"created": created, "liq": 0.0, "grad": False})
        if created is not None and (c["created"] is None or created < c["created"]):
            c["created"] = created
        c["liq"] = max(c["liq"], num(t.get("liquidityUsd")) or 0.0)
        c["grad"] = c["grad"] or str(t.get("status") or "").lower() == "graduated"
    total = rugged = 0
    cutoff_ms = (now - timedelta(hours=DEV_RUG_MIN_AGE_H)).timestamp() * 1000
    for c in coins.values():
        if c["created"] is None or c["created"] > cutoff_ms:
            continue
        total += 1
        if c["grad"] and c["liq"] < DEV_RUG_MAX_LIQ_USD:
            rugged += 1
    return total, rugged


def current_mode():
    """'watch' or 'block'. Env SKEPTIC_MODE overrides the constant, if set."""
    raw = (os.environ.get("SKEPTIC_MODE") or SKEPTIC_MODE or "watch").strip().lower()
    return raw if raw in ("watch", "block") else "watch"


def apply_mode(decision, allowed):
    """In watch mode, a block becomes would_block and the buy is allowed."""
    mode = current_mode()
    if mode == "watch" and not allowed:
        if decision == "block":
            decision = "would_block"
        elif decision == "block-no-data":
            decision = "would_block-no-data"
        allowed = True
    return decision, allowed, mode


# --------------------------------------------------------------------------
# check()
# --------------------------------------------------------------------------

def _evaluate(mint, st, dev_cache, now):
    """Run the rules. Returns (blocks [(rule, text)], missing [text], notes [text], metrics).

    missing = a lookup failed (fail-open/closed applies); notes = data came back but
    was too thin to judge a rule (e.g. a brand-new coin with few buys) -> no block.
    """
    blocks, missing, notes, m = [], [], [], {}

    # 1) token info: bundlers, creator, snipers/insiders (logged only)
    info = None
    try:
        info = st.get(f"/tokens/{quote(mint)}")
        if not isinstance(info, dict):
            raise NoData("token info had an unexpected shape")
    except NoData as e:
        missing.append(f"token info: {e}")
        info = None
    if info is not None:
        m["sniper_pct"] = risk_pct(info, "snipers")
        m["insider_pct"] = risk_pct(info, "insiders")
        pct = bundler_pct_from_info(info)
        if pct is None:
            try:
                pct = bundler_pct_from_bundlers(st.get(f"/tokens/{quote(mint)}/bundlers"))
            except NoData as e:
                missing.append(f"bundlers: {e}")
        if pct is None and not any(x.startswith("bundlers:") for x in missing):
            missing.append("bundlers: not in response")
        m["bundler_pct"] = pct
        if pct is not None and pct > BUNDLER_MAX_PCT:
            blocks.append(("bundlers", f"bundlers hold {pct:.1f}% of supply (over {BUNDLER_MAX_PCT:g}%)"))
            return blocks, missing, notes, m    # save the rest of the budget

    # 2) recent trades: botted + uniform
    try:
        trades = st.get(f"/v2/trades/{quote(mint)}", {"limit": TRADES_LIMIT, "fields": "basic"})
        buys = buys_from_trades(trades)
        n, uniq, ratio = botted_stats(buys)
        cv, same = uniform_stats(buys)
        m.update(buys=n, unique_buyers=uniq, unique_ratio=ratio, buy_cv=cv, same_size_share=same)
        if n >= BOT_MIN_BUYS and ratio is not None and ratio < BOT_MIN_UNIQUE_RATIO:
            blocks.append(("botted", f"botted: {uniq} wallets made {n} buys "
                                     f"(ratio {ratio:.2f}, under {BOT_MIN_UNIQUE_RATIO:g})"))
        if n >= UNIFORM_MIN_BUYS:
            if cv is not None and cv < UNIFORM_MAX_CV:
                blocks.append(("uniform", f"buy sizes too uniform (CV {cv:.2f}, under {UNIFORM_MAX_CV:g})"))
            elif same is not None and same >= UNIFORM_MAX_SAME_SHARE:
                blocks.append(("uniform", f"buy sizes too uniform ({same:.0%} of buys the same size)"))
        else:
            notes.append(f"only {n} recent buys, botted/uniform not judged")
    except NoData as e:
        missing.append(f"trades: {e}")

    # 3) dev history
    dev = creator_from_info(info) if info else None
    m["dev_wallet"] = dev or ""
    if not dev:
        if info is not None:
            missing.append("dev: creator wallet unknown")
    else:
        cached = dev_cache.get(dev)
        if cached and (now - (parse_time(cached.get("t")) or now)).total_seconds() < CACHE_DEV_H * 3600:
            total, rugged = cached["coins"], cached["rugs"]
        else:
            try:
                resp = st.get(f"/deployer/{quote(dev)}", {"page": 1, "limit": DEPLOYER_LIMIT})
                total, rugged = dev_rug_stats(resp, mint, now)
                dev_cache[dev] = {"t": iso(now), "coins": total, "rugs": rugged}
            except NoData as e:
                missing.append(f"dev: {e}")
                total = rugged = None
        m["dev_coins"], m["dev_rugs"] = total, rugged
        if total and rugged is not None and rugged >= DEV_MIN_RUGS and rugged / total >= DEV_MIN_RUG_SHARE:
            blocks.append(("dev_rugs", f"dev wallet rugged {rugged} of {total} earlier coins"))
    return blocks, missing, notes, m


def check(bot_name, mint, context=None):
    """Last check before a paper buy. Returns (allowed, reasons, details). Never raises.

    context: dict with optional symbol, price, mcap (used for logging only).
    """
    context = context or {}
    try:
        return _check(bot_name, mint, context)
    except Exception as e:     # absolutely never break a bot run
        reason = f"no data (skeptic error {type(e).__name__})"
        log(f"{bot_name} {context.get('symbol') or mint}: {reason}")
        return FAIL_OPEN, [reason], {"decision": "allow-no-data" if FAIL_OPEN else "block-no-data"}


def _finish(row, decision, allowed, reasons, rules, mode, cached="no"):
    decision, allowed, mode = apply_mode(decision, allowed)
    row["decision"] = decision
    row["reasons"] = "; ".join(reasons)
    row["rules"] = rules
    row["mode"] = mode
    row["cached"] = cached
    append_check(row)
    return allowed, reasons, row


def _check(bot_name, mint, context):
    now = utcnow()
    symbol = str(context.get("symbol") or (mint or "")[:6])
    row = dict(time_utc=iso(now), bot=bot_name, mint=mint or "", symbol=symbol,
               price=fmt(num(context.get("price")), ".10g"), mcap=fmt(num(context.get("mcap")), ".0f"))
    if not mint:
        return FAIL_OPEN, ["no data (no mint)"], row

    cache = read_json(CACHE, {})
    coins = cache.setdefault("coins", {})
    devs = cache.setdefault("devs", {})
    hit = coins.get(mint)
    if hit:
        age_s = (now - (parse_time(hit.get("t")) or now - timedelta(days=1))).total_seconds()
        flagged = bool(hit.get("flagged"))
        ttl = CACHE_BLOCK_H * 3600 if flagged else CACHE_ALLOW_MIN * 60
        if age_s < ttl:
            reasons = hit.get("reasons") or []
            row.update({k: hit.get(k, "") for k in CHECK_FIELDS if k in hit and k not in row})
            raw = "block" if flagged else "allow"
            if not flagged and hit.get("decision") in ("allow-no-data", "block-no-data"):
                raw = hit["decision"]
            allowed = not flagged
            row["api_calls"] = "0"
            allowed, reasons, row = _finish(row, raw, allowed, reasons, hit.get("rules", ""),
                                            current_mode(), cached="yes")
            log(f"{bot_name} {symbol}: {row['decision']} (cached) {row['reasons']}")
            return allowed, reasons, row

    state = read_json(STATE, {})
    st = STClient(state, now, time.monotonic() + CHECK_BUDGET_S)
    try:
        blocks, missing, notes, m = _evaluate(mint, st, devs, now)
    finally:
        try:
            write_json(STATE, state)
        except Exception:
            pass

    for k in ("bundler_pct", "unique_ratio", "buy_cv", "same_size_share", "sniper_pct", "insider_pct"):
        row[k] = fmt(m.get(k), ".3g")
    for k in ("buys", "unique_buyers", "dev_coins", "dev_rugs"):
        row[k] = "" if m.get(k) is None else str(m[k])
    row["dev_wallet"] = m.get("dev_wallet", "")
    row["api_calls"] = str(st.calls)

    if blocks:
        decision, allowed = "block", False
        reasons = [t for _, t in blocks]
        rules = ";".join(r for r, _ in blocks)
    elif missing and not FAIL_OPEN:
        decision, allowed = "block-no-data", False
        reasons = [f"no data ({'; '.join(missing)})"]
        rules = "no_data"
    elif missing:
        decision, allowed = "allow-no-data", True
        reasons = [f"no data ({'; '.join(missing)})"] + notes
        rules = ""
    else:
        decision, allowed, reasons = "allow", True, notes
        rules = ""
    allowed, reasons, row = _finish(row, decision, allowed, reasons, rules, current_mode(), cached="no")

    # Cache clean answers only (a no-data answer should be retried next time).
    # Store the rule result (flagged), not the mode-specific decision, so a later
    # switch from watch to block still uses the same evidence.
    if row["decision"] in ("block", "would_block", "allow"):
        keep = {k: row[k] for k in ("bundler_pct", "buys", "unique_buyers", "unique_ratio", "buy_cv",
                                    "same_size_share", "dev_wallet", "dev_coins", "dev_rugs",
                                    "sniper_pct", "insider_pct")}
        flagged = row["decision"] in ("block", "would_block")
        coins[mint] = dict(keep, t=iso(now), flagged=flagged, rules=row["rules"], reasons=reasons)
    cutoff = now - timedelta(hours=max(CACHE_BLOCK_H, CACHE_DEV_H) + 1)
    cache["coins"] = {k: v for k, v in coins.items() if (parse_time(v.get("t")) or now) > cutoff}
    cache["devs"] = {k: v for k, v in devs.items() if (parse_time(v.get("t")) or now) > cutoff}
    try:
        write_json(CACHE, cache)
    except Exception:
        pass

    if row["decision"] == "block":
        log(f"BLOCK {bot_name} {symbol} {mint}: {row['reasons']}")
    elif row["decision"] == "would_block":
        log(f"WOULD BLOCK {bot_name} {symbol} {mint} (watch, buy allowed): {row['reasons']}")
    elif row["decision"] == "allow-no-data":
        log(f"{bot_name} {symbol}: skeptic: {row['reasons']} -> buy allowed (fail open)")
    else:
        log(f"{bot_name} {symbol}: {row['decision']} ({st.calls} API calls) {row['reasons']}".rstrip())
    return allowed, reasons, row


# --------------------------------------------------------------------------
# Outcomes: what did checked coins do 1h / 6h later? (DEX Screener, free)
# --------------------------------------------------------------------------

def dex_prices(mints):
    """(prices, checked): best-liquidity priceUsd per mint. pump.fun pairs have no
    liquidity figure, which is fine; we only need the price."""
    prices, best, checked = {}, {}, set()
    mints = sorted({m for m in mints if m})
    for i in range(0, len(mints), 30):
        chunk = mints[i:i + 30]
        try:
            pairs = http_json(f"{DEX_API}/tokens/v1/solana/{quote(','.join(chunk), safe=',')}", timeout=15)
        except Exception as e:
            log(f"DEX Screener lookup failed ({type(e).__name__})")
            continue
        checked.update(chunk)
        if isinstance(pairs, dict):
            pairs = pairs.get("pairs") or []
        for p in pairs or []:
            mint = ((p or {}).get("baseToken") or {}).get("address")
            price = num(p.get("priceUsd"))
            if mint not in chunk or not price:
                continue
            liq = num((p.get("liquidity") or {}).get("usd")) or 0.0
            if mint not in prices or liq > best[mint]:
                prices[mint], best[mint] = price, liq
    return prices, checked


def due(row, now):
    t = parse_time(row.get("time_utc"))
    if t is None:
        return []
    age_h = (now - t).total_seconds() / 3600
    return [(lab, lo, hi, age_h) for lab, lo, hi in FOLLOWUPS
            if row.get(f"price_{lab}") in (None, "") and age_h >= lo]


def result(chg):
    return "won" if chg > WIN_THRESHOLD else "lost"


def age_hours(row, now):
    t = parse_time(row.get("time_utc"))
    if t is None:
        return None
    return (now - t).total_seconds() / 3600


def path_pending(row, now):
    """Still collecting 6h max/min samples (or ready to close the window)."""
    if not num(row.get("price")):
        return False
    age = age_hours(row, now)
    if age is None:
        return False
    return row.get("path_done") != "yes" and age >= 0


def apply_sample(row, price, now, pool_gone=False):
    """Update running max/min and first-hit times from one DEX Screener price.

    hit_stop40_first (the 'hit -40% first' flag) is yes if we saw a -40% print
    at a time when we had not yet seen a +3% (WIN_THRESHOLD) print. That is the
    more useful question: would a -40% stop have fired before the coin was ever
    ahead? (Comparing to when the running max was set is weaker, because the
    max is often set on the first sample even if that sample is only slightly
    up.) Samples are ~5 minutes apart, so a wick between runs can be missed.
    """
    p0 = num(row.get("price"))
    if not p0:
        return
    p = 0.0 if pool_gone else price
    if p is None:
        return
    chg = p / p0 - 1
    when = iso(now)
    mx = num(row.get("max_price_6h"))
    if mx is None or p > mx:
        row["max_price_6h"] = f"{p:.10g}"
        row["max_chg_6h"] = f"{chg:.4f}"
        row["max_price_utc"] = when
    mn = num(row.get("min_price_6h"))
    if mn is None or p < mn:
        row["min_price_6h"] = f"{p:.10g}"
        row["min_chg_6h"] = f"{chg:.4f}"
        row["min_price_utc"] = when
    if chg >= WIN_THRESHOLD and not row.get("win_utc"):
        row["win_utc"] = when
    if chg <= -STOP40 and not row.get("stop40_utc"):
        row["stop40_utc"] = when


def close_path(row):
    """Freeze the 6h path and set hit_stop40_first from the first-hit times."""
    row["path_done"] = "yes"
    stop, win = row.get("stop40_utc") or "", row.get("win_utc") or ""
    if stop and (not win or stop < win):
        row["hit_stop40_first"] = "yes"   # -40% was observed before +3% ever was
    else:
        row["hit_stop40_first"] = "no"    # never hit -40%, or +3% came first


def update_outcomes(now=None):
    """Fill 1h/6h snapshots and sample the 0-6h path. DEX Screener only, batched 30."""
    now = now or utcnow()
    rows = read_csv(CHECKS)
    snap = [r for r in rows if due(r, now) and num(r.get("price"))]
    path = [r for r in rows if path_pending(r, now)]
    # Quotes for snapshots still inside their window, and for every open 6h path.
    live = []
    for r in snap:
        if any(age <= hi for _, _, hi, age in due(r, now)):
            live.append(r["mint"])
    live += [r["mint"] for r in path]
    live = [m for m in dict.fromkeys(live) if m]
    if not snap and not path:
        log("outcomes: nothing due")
        return 0
    prices, checked = dex_prices(live) if live else ({}, set())
    filled = 0
    for r in rows:
        p0 = num(r.get("price"))
        if not p0:
            continue
        for lab, lo, hi, age_h in due(r, now):
            p = prices.get(r["mint"])
            if age_h > hi:
                r[f"price_{lab}"] = "n/a"         # no run inside that window
            elif p:
                chg = p / p0 - 1
                r.update({f"price_{lab}": f"{p:.10g}", f"chg_{lab}": f"{chg:.4f}", f"result_{lab}": result(chg)})
                filled += 1
            elif r["mint"] in checked and age_h >= lo + 0.25:
                r.update({f"price_{lab}": "0", f"chg_{lab}": "-1", f"result_{lab}": "lost"})  # pool gone
                filled += 1
        if path_pending(r, now):
            age = age_hours(r, now)
            p = prices.get(r["mint"])
            if p:
                apply_sample(r, p, now)
                filled += 1
            elif r["mint"] in checked:
                apply_sample(r, 0.0, now, pool_gone=True)
                filled += 1
            if age is not None and age >= PATH_HOURS:
                close_path(r)
    write_csv(CHECKS, rows, CHECK_FIELDS)
    log(f"outcomes: filled {filled} price samples for {len(snap)} snapshots / {len(path)} path checks")
    return filled


def main(argv):
    try:
        if "--update-outcomes" in argv:
            update_outcomes()
            return 0
        if len(argv) >= 2 and not argv[1].startswith("-"):
            # Manual one-off: python3 skeptic.py <mint>   (logs as bot "manual")
            allowed, reasons, _ = check("manual", argv[1], {})
            print("ALLOW" if allowed else "BLOCK", "; ".join(reasons))
            return 0
        print(__doc__)
        return 0
    except Exception as e:
        log(f"failed ({type(e).__name__}: {e})")
        return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
