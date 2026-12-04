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

Free rules (DEX Screener / GeckoTerminal / tracker coins.csv only, no Solana Tracker):
  one_candle      Over ONE_CANDLE_MIN_SHARE of the rise from the launch price to the
                  price at the check happened in the first ONE_CANDLE_WINDOW_S seconds
                  after launch (1-minute GeckoTerminal candles, see watch_chart_rules()).
  few_holders     Under FEW_HOLDERS_MIN holders, or top 10 holders over
                  TOP10_MAX_PCT % (tracker-logged data_tracker/coins.csv, rows logged
                  before the check).
  dev_holds       The dev wallet holds over DEV_HOLDS_MAX_PCT % of supply (tracker
                  coins.csv dev_pct, rows logged before the check).
  copycat_launch  At least COPYCAT_MIN_OTHERS OTHER mints with the same symbol or the
                  same name (case-insensitive, trimmed) were launched in the
                  COPYCAT_WINDOW_H hours before the check. The current coin does not
                  count. See copycat_others().
They also run when the Solana Tracker daily cap is used up.

How a hit is treated:
  BLOCK_NOW = {"few_holders", "dev_holds"}: for bot "doubler" a hit actually BLOCKS
    the buy (decision=block), whatever SKEPTIC_MODE is. For main/quick these two
    stay watch-only (decision=would_block, buy allowed).
  one_candle, copycat_launch and the Solana Tracker rules (bundlers, botted,
    uniform, dev_rugs) follow SKEPTIC_MODE: watch logs would_block and allows the
    buy, block blocks it.
  decisions: allow, allow-no-data, would_block (flagged but bought), block (not
    bought). would_block-no-data / block-no-data only if FAIL_OPEN is False.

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

# --- Free rules (one_candle, few_holders, dev_holds, copycat_launch) ----------
# BLOCK_NOW: these rules actually block, but ONLY for the doubler, whatever
# SKEPTIC_MODE is. For main/quick they stay watch-only (log would_block).
BLOCK_NOW = frozenset({"few_holders", "dev_holds"})
BLOCK_NOW_BOTS = frozenset({"doubler"})
# one_candle and copycat_launch follow SKEPTIC_MODE like the Solana Tracker rules.
FREE_RULES = frozenset({"one_candle", "few_holders", "dev_holds", "copycat_launch"})

ONE_CANDLE_WINDOW_S = 120         # "first 2 minutes" after launch
ONE_CANDLE_MIN_SHARE = 0.60      # hit if over 60% of the rise happened in that window
FEW_HOLDERS_MIN = 50             # hit if under 50 holders ...
TOP10_MAX_PCT = 40.0             # ... or top 10 hold over 40%
DEV_HOLDS_MAX_PCT = 15.0         # hit if the dev wallet holds over 15% of supply
COPYCAT_WINDOW_H = 2.0           # "in the last 2 hours"
COPYCAT_MIN_OTHERS = 2           # hit if 2+ OTHER mints with the same symbol or name
WATCH_HTTP_TIMEOUT_S = 3         # per free request (DEX Screener / GeckoTerminal)
WATCH_BUDGET_S = 6               # stop starting new free lookups after this many seconds
WATCH_CACHE_MIN = 10             # reuse chart lookups for the same coin + check time within 10 min
GT_API = "https://api.geckoterminal.com/api/v2"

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
TRACKER_COINS = Path(os.environ.get("SKEPTIC_TRACKER_COINS") or ROOT / "data_tracker" / "coins.csv")

CHECK_FIELDS = [
    "time_utc", "bot", "mint", "symbol", "price", "mcap", "decision", "rules", "reasons",
    "bundler_pct", "buys", "unique_buyers", "unique_ratio", "buy_cv", "same_size_share",
    "dev_wallet", "dev_coins", "dev_rugs", "sniper_pct", "insider_pct", "api_calls", "cached",
    "price_1h", "chg_1h", "result_1h", "price_6h", "chg_6h", "result_6h",
    "max_price_6h", "max_chg_6h", "max_price_utc",
    "min_price_6h", "min_chg_6h", "min_price_utc",
    "win_utc", "stop40_utc", "hit_stop40_first", "path_done", "mode",
    # Free rules (added at the end so older files keep their column order)
    "watch_rules", "block_rules", "watch_notes", "launch_utc", "launch_pool", "launch_price",
    "price_2m", "one_candle_share", "holders", "top10_pct", "dev_pct", "holders_source",
    "copycat_symbol_others", "copycat_name_others", "tracker_filter", "tracker_filter_reason",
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


def checks_fields():
    """Column list for checks.csv: the file's own header (if any) plus any CHECK_FIELDS
    it lacks, appended at the end. Old rows keep their columns; new columns are blank
    for them, so readers by column name (reviewer.py, csv.DictReader) keep working."""
    header = []
    if CHECKS.exists():
        try:
            with open(CHECKS, newline="", encoding="utf-8") as f:
                header = next(csv.reader(f), [])
        except Exception:
            header = []
    header = [h for h in header if h]
    return header + [c for c in CHECK_FIELDS if c not in header] if header else list(CHECK_FIELDS)


def ensure_checks_header():
    """If checks.csv exists with an older header, rewrite it once with the new columns
    added at the end (same rows). Returns the column list to use."""
    fields = checks_fields()
    if CHECKS.exists():
        try:
            with open(CHECKS, newline="", encoding="utf-8") as f:
                header = next(csv.reader(f), [])
            if header and header != fields:
                write_csv(CHECKS, read_csv(CHECKS), fields)
        except Exception:
            pass
    return fields


def append_check(row):
    DATA.mkdir(parents=True, exist_ok=True)
    fields = ensure_checks_header()
    new = not CHECKS.exists()
    with open(CHECKS, "a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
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
# Free rules: one_candle, few_holders, dev_holds, copycat_launch
# --------------------------------------------------------------------------
#
# See the docstring and BLOCK_NOW above for how a hit is treated.
#
# Data sources (all free, no key, no Solana Tracker calls):
#   pools    DEX Screener /token-pairs/v1/solana/{mint} (pairs where the coin is the
#            base token) + GeckoTerminal /networks/solana/tokens/{mint}/pools
#            (only pools whose base_token is the coin). The launch pool is the
#            earliest-created of these. Pools where the coin is the QUOTE token are
#            other coins' curves and are ignored.
#   candles  GeckoTerminal /networks/solana/pools/{pool}/ohlcv/minute?aggregate=1
#            &currency=usd&token={mint}&before_timestamp={check time}. 1-minute
#            candles. GeckoTerminal omits minutes with no trades.
#   tracker  data_tracker/coins.csv (already logged by tracker.py; read only):
#            holders, top10_pct, dev_pct, symbol, name, age_min, filter.
#
# Approximations (1-minute resolution):
#   launch time   = launch pool's created time.
#   launch price  = open of the first candle of the launch pool.
#   price at +2m  = close of the last candle that STARTED before launch + 2 min, so
#                   it can include up to ~1 minute after the 2-minute mark. If the
#                   check is itself within 2 minutes of launch, price at +2m = the
#                   price at the check (everything so far is inside the window).
#   current price = the bot's price at the check (context), else the last candle close.
#   one_candle_share = (price_2m - launch) / (current - launch). No flag if the coin
#                   is not above its launch price at the check.


def _watch_get(url, deadline, params=None):
    left = deadline - time.monotonic()
    if left < 0.5:
        raise NoData("out of time for free lookups")
    return http_json(url, params, timeout=min(WATCH_HTTP_TIMEOUT_S, left))


def _pool_time(v):
    if isinstance(v, (int, float)):
        return datetime.fromtimestamp(v / 1000, timezone.utc)
    return parse_time(v)


def watch_pools(mint, deadline):
    """Pools where `mint` is the base token: [(created, pool, dex)], oldest first.
    Also returns notes about failed lookups."""
    found, notes = {}, []
    try:
        pairs = _watch_get(f"{DEX_API}/token-pairs/v1/solana/{quote(mint)}", deadline)
        if isinstance(pairs, dict):
            pairs = pairs.get("pairs") or []
        for p in pairs or []:
            if ((p or {}).get("baseToken") or {}).get("address") != mint:
                continue
            t = _pool_time(p.get("pairCreatedAt"))
            if t and p.get("pairAddress"):
                liq = num((p.get("liquidity") or {}).get("usd")) or 0.0
                found[p["pairAddress"]] = (t, p["pairAddress"], p.get("dexId") or "", liq)
    except Exception as e:
        notes.append(f"dex pairs: {e if isinstance(e, NoData) else type(e).__name__}")
    try:
        d = _watch_get(f"{GT_API}/networks/solana/tokens/{quote(mint)}/pools", deadline)
        for p in (d or {}).get("data") or []:
            a = p.get("attributes") or {}
            base = (((p.get("relationships") or {}).get("base_token") or {}).get("data") or {}).get("id") or ""
            if base.removeprefix("solana_") != mint:
                continue
            t = _pool_time(a.get("pool_created_at"))
            dex = (((p.get("relationships") or {}).get("dex") or {}).get("data") or {}).get("id") or ""
            if t and a.get("address") and a["address"] not in found:
                found[a["address"]] = (t, a["address"], dex, num(a.get("reserve_in_usd")) or 0.0)
    except Exception as e:
        notes.append(f"gecko pools: {e if isinstance(e, NoData) else type(e).__name__}")
    return sorted(found.values()), notes


def watch_candles(pool, mint, at, deadline):
    """1-minute USD candles for `mint` in `pool`, up to `at`. [(start_epoch, o, h, l, c)]."""
    d = _watch_get(f"{GT_API}/networks/solana/pools/{quote(pool)}/ohlcv/minute", deadline,
                   {"aggregate": 1, "limit": 1000, "currency": "usd", "token": mint,
                    "before_timestamp": int(at.timestamp()) + 60})
    out = []
    for c in (((d or {}).get("data") or {}).get("attributes") or {}).get("ohlcv_list") or []:
        try:
            ts, o, h, l, cl = int(c[0]), float(c[1]), float(c[2]), float(c[3]), float(c[4])
        except (TypeError, ValueError, IndexError):
            continue
        if ts <= at.timestamp() and o > 0 and cl > 0:
            out.append((ts, o, h, l, cl))
    return sorted(out)


def one_candle_share(candles, launch, now, current):
    """(share, launch_price, price_2m). See approximations above."""
    if not candles or not current:
        return None, None, None
    launch_px = candles[0][1]
    t2 = launch.timestamp() + ONE_CANDLE_WINDOW_S
    if now.timestamp() < t2:
        p2 = current
    else:
        before = [c for c in candles if c[0] < t2]
        p2 = before[-1][4] if before else None
    if p2 is None or current <= launch_px:
        return None, launch_px, p2
    return (p2 - launch_px) / (current - launch_px), launch_px, p2


def watch_chart_rules(mint, now, current, mcap, deadline):
    """one_candle from free candles. Returns (hits, notes, fields). Never raises."""
    hits, notes, f = [], [], {}
    pools, pnotes = watch_pools(mint, deadline)
    notes += pnotes
    pools = [p for p in pools if p[0] <= now + timedelta(minutes=1)]
    if not pools:
        notes.append("one_candle: no pool found")
        return hits, notes, f
    # one_candle: launch pool = earliest pool. One GeckoTerminal OHLCV request.
    launch, launch_pool, launch_dex = pools[0][:3]
    try:
        lc = watch_candles(launch_pool, mint, now, deadline)
    except Exception as e:
        lc = []
        notes.append(f"candles {launch_pool[:6]}: {e if isinstance(e, NoData) else type(e).__name__}")
    share, launch_px, p2 = one_candle_share(lc, launch, now, current)
    f.update(launch_utc=iso(launch), launch_pool=f"{launch_dex}:{launch_pool}")
    if launch_px:
        f["launch_price"] = f"{launch_px:.6g}"
    if p2:
        f["price_2m"] = f"{p2:.6g}"
    if share is None:
        if not lc:
            notes.append("one_candle: no candles on the launch pool")
        else:
            notes.append("one_candle: not above launch price, not judged")
    else:
        f["one_candle_share"] = f"{share:.3f}"
        if share > ONE_CANDLE_MIN_SHARE:
            hits.append(("one_candle", f"one-candle launch: {share:.0%} of the rise from launch "
                                       f"happened in the first {ONE_CANDLE_WINDOW_S // 60} min "
                                       f"(over {ONE_CANDLE_MIN_SHARE:.0%})"))

    return hits, notes, f


def _norm(text):
    return (text or "").strip().lower()


def tracker_rows_before(mint, now):
    """Tracker coins.csv rows for `mint` logged at or before `now` (oldest first)."""
    out = []
    try:
        for r in read_csv(TRACKER_COINS):
            if r.get("mint") != mint:
                continue
            t = parse_time(r.get("time_utc"))
            # Only rows logged before the check: nothing newer than what the bot could see.
            if t is None or t > now:
                continue
            out.append((t, r))
    except Exception:
        return []
    return [r for _, r in sorted(out, key=lambda x: x[0])]


def tracker_row_before(mint, now):
    rows = tracker_rows_before(mint, now)
    return rows[-1] if rows else None


def holder_dev_data_available(mint, now=None):
    """True if the tracker logged a coins.csv row for `mint` (at or before `now`) that
    has holders or dev_pct. Used by the doubler to wait for holder data. Never raises;
    an unreadable file counts as 'no data'."""
    try:
        now = now or utcnow()
        for r in tracker_rows_before(mint, now):
            if num(r.get("holders")) is not None or num(r.get("dev_pct")) is not None:
                return True
    except Exception:
        pass
    return False


def tracker_filter_for(mint, now=None):
    """(filter, filter_reason) from the tracker's latest coins.csv row at or before now."""
    try:
        r = tracker_row_before(mint, now or utcnow())
        if r:
            return (r.get("filter") or "").strip(), (r.get("filter_reason") or "").strip()
    except Exception:
        pass
    return "", ""


def _launch_time(r):
    """Estimated launch = tracker first-seen time minus the logged age_min."""
    t = parse_time(r.get("time_utc"))
    age = num(r.get("age_min"))
    if t is None:
        return None
    return t - timedelta(minutes=age) if age is not None and age >= 0 else t


def copycat_others(mint, now, symbol="", name=""):
    """Copycat launches. Returns (symbol_others, name_others, union) = sets of OTHER mints.

    Definition (current coin NOT counted):
      an OTHER mint counts if
        - the tracker logged it (its coins.csv row time_utc) at or before the check, and
        - its estimated launch time (row time_utc - age_min) is within the
          COPYCAT_WINDOW_H hours before the check, and
        - its symbol equals this coin's symbol, or its name equals this coin's name
          (case-insensitive, trimmed; blank names/symbols never match).
      copycat_launch hits if |union| >= COPYCAT_MIN_OTHERS (2).
    """
    sym_o, name_o = set(), set()
    sym, nm = _norm(symbol), _norm(name)
    if not sym and not nm:
        return sym_o, name_o, set()
    start = now - timedelta(hours=COPYCAT_WINDOW_H)
    try:
        rows = read_csv(TRACKER_COINS)
    except Exception:
        return sym_o, name_o, set()
    for o in rows:
        om = o.get("mint")
        if not om or om == mint:
            continue
        seen = parse_time(o.get("time_utc"))
        if seen is None or seen > now:
            continue
        lt = _launch_time(o)
        if lt is None or lt < start or lt > now:
            continue
        if sym and _norm(o.get("symbol")) == sym:
            sym_o.add(om)
        if nm and _norm(o.get("name")) == nm:
            name_o.add(om)
    return sym_o, name_o, sym_o | name_o


def tracker_rules(mint, now, symbol=""):
    """few_holders, dev_holds, copycat_launch + tracker filter, from coins.csv only.
    Returns (hits, notes, fields, has_holder_dev_data)."""
    hits, notes, f = [], [], {}
    row = tracker_row_before(mint, now)
    has_data = False
    if row is None:
        notes.append("few_holders/dev_holds: no tracker row before the check")
    else:
        age_min = (now - parse_time(row["time_utc"])).total_seconds() / 60
        f["holders_source"] = f"tracker:{row.get('sources') or '?'} {age_min:.1f}m before check"
        holders, top10, dev = num(row.get("holders")), num(row.get("top10_pct")), num(row.get("dev_pct"))
        has_data = holders is not None or dev is not None
        if holders is not None:
            f["holders"] = f"{holders:.0f}"
        if top10 is not None:
            f["top10_pct"] = f"{top10:.4g}"
        if dev is not None:
            f["dev_pct"] = f"{dev:.4g}"
        f["tracker_filter"] = (row.get("filter") or "").strip()
        f["tracker_filter_reason"] = (row.get("filter_reason") or "").strip()

        # few_holders
        if holders is None and top10 is None:
            notes.append("few_holders: no tracker holder data")
        else:
            why = []
            if holders is not None and holders < FEW_HOLDERS_MIN:
                why.append(f"{holders:.0f} holders (under {FEW_HOLDERS_MIN})")
            if top10 is not None and top10 > TOP10_MAX_PCT:
                why.append(f"top 10 hold {top10:.1f}% (over {TOP10_MAX_PCT:g}%)")
            if why:
                hits.append(("few_holders", "few holders: " + ", ".join(why)))
            elif holders is None or top10 is None:
                notes.append("few_holders: " + ("holders" if holders is None else "top10") + " not logged")
        # dev_holds
        if dev is None:
            notes.append("dev_holds: dev % not logged")
        elif dev > DEV_HOLDS_MAX_PCT:
            hits.append(("dev_holds", f"dev holds {dev:.1f}% of supply (over {DEV_HOLDS_MAX_PCT:g}%)"))

    # copycat_launch: this coin's symbol/name from its tracker row, else the bot's symbol
    csym = (row.get("symbol") if row else "") or symbol
    cname = (row.get("name") if row else "") or ""
    if _norm(csym) or _norm(cname):
        s_o, n_o, u = copycat_others(mint, now, csym, cname)
        f["copycat_symbol_others"] = str(len(s_o))
        f["copycat_name_others"] = str(len(n_o))
        if len(u) >= COPYCAT_MIN_OTHERS:
            hits.append(("copycat_launch", f"copycat launch: {len(u)} other coins with the same "
                                           f"symbol/name launched in the last {COPYCAT_WINDOW_H:g}h "
                                           f"({COPYCAT_MIN_OTHERS}+)"))
    else:
        notes.append("copycat_launch: symbol/name unknown")
    return hits, notes, f, has_data


def _chart_cache_get(cache, key, now):
    """Reuse chart fields for the same coin and check time (e.g. backtests) within
    WATCH_CACHE_MIN minutes. Live checks a few minutes apart are computed again."""
    ent = ((cache or {}).get("watch") or {}).get(key)
    if not ent:
        return None
    t = parse_time(ent.get("t"))
    if t is None or abs((now - t).total_seconds()) > WATCH_CACHE_MIN * 60:
        return None
    return ent


def _chart_cache_put(cache, key, now, hits, notes, fields):
    w = cache.setdefault("watch", {})
    w[key] = {"t": iso(now), "hits": hits, "notes": notes, "fields": fields}
    cutoff = now - timedelta(hours=CACHE_BLOCK_H + 1)
    cache["watch"] = {k: v for k, v in w.items() if (parse_time(v.get("t")) or now) > cutoff}


def run_free_rules(mint, now, context, chart=True):
    """All free rules (one_candle, few_holders, dev_holds, copycat_launch).
    Returns (hits [(rule, text)], notes, fields). Never raises.
    chart=False skips the DEX Screener / GeckoTerminal candle lookups (shadow rows)."""
    hits, notes, fields = [], [], {}
    try:
        h, n, f, _ = tracker_rules(mint, now, context.get("symbol") or "")   # local file, no network
        hits += h; notes += n; fields.update(f)
    except Exception as e:
        notes.append(f"tracker rules: error {type(e).__name__}")
    if not chart:
        notes.append("one_candle: not checked for shadow rows")
        hits = [(r, t) for r, t in hits if r in FREE_RULES]
        return hits, notes, fields
    cache = read_json(CACHE, {})
    key = f"{mint}|{fmt(num(context.get('price')), '.10g')}|{iso(now)}"
    ent = _chart_cache_get(cache, key, now)
    if ent:
        hits += [tuple(x) for x in ent.get("hits") or []]
        notes += list(ent.get("notes") or [])
        fields.update(ent.get("fields") or {})
    else:
        try:
            deadline = time.monotonic() + WATCH_BUDGET_S
            h, n, f = watch_chart_rules(mint, now, num(context.get("price")),
                                        num(context.get("mcap")), deadline)
        except Exception as e:
            h, n, f = [], [f"chart rules: error {type(e).__name__}"], {}
        hits += h; notes += n; fields.update(f)
        try:
            _chart_cache_put(cache, key, now, h, n, f)
            write_json(CACHE, cache)
        except Exception:
            pass
    hits = [(r, t) for r, t in hits if r in FREE_RULES]   # drops removed rules from old caches
    return hits, notes, fields


def blocks_now(rule, bot):
    """True if a hit of `rule` must actually block this bot's buy right now.
    BLOCK_NOW rules block only the doubler, whatever SKEPTIC_MODE is."""
    return rule in BLOCK_NOW and (bot or "") in BLOCK_NOW_BOTS


def merge_free_rules(row, decision, allowed, reasons, rules, hits, notes, fields, mode):
    """Merge free-rule hits into the Solana Tracker result.

    - A hit that blocks (BLOCK_NOW on the doubler, or a mode-following rule while
      SKEPTIC_MODE=block) sets decision=block and allowed=False.
    - Any other hit only turns allow / allow-no-data into would_block; allowed is
      unchanged.
    - block_rules / watch_rules columns list which rules did which.
    """
    bot = row.get("bot") or ""
    row.update({k: v for k, v in fields.items()})
    blocking, watching = [], []
    for r, t in hits:
        if blocks_now(r, bot) or (r not in BLOCK_NOW and mode == "block"):
            blocking.append((r, t))
        else:
            watching.append((r, t))
    row["block_rules"] = ";".join(r for r, _ in blocking)
    row["watch_rules"] = ";".join(r for r, _ in watching)
    row["watch_notes"] = "; ".join(notes)
    if hits:
        rule_list = [x for x in (rules or "").split(";") if x]
        for r, _ in hits:
            if r not in rule_list:
                rule_list.append(r)
        rules = ";".join(rule_list)
        reasons = list(reasons) + [f"{t} [block]" for _, t in blocking]
        reasons = reasons + [f"{t} [watch-only]" for _, t in watching]
    if blocking:
        decision, allowed = "block", False
    elif watching and decision in ("allow", "allow-no-data"):
        decision = "would_block"
    return decision, allowed, reasons, rules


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
    row["mode"] = mode
    row["cached"] = cached
    # Solana Tracker rules' own result (after SKEPTIC_MODE), before the free rules are
    # merged in. The cache stores only this, so a free-rule hit (e.g. a BLOCK_NOW block
    # for the doubler) is never replayed from the cache for another bot.
    row["_st_decision"] = decision
    row["_st_allowed"] = allowed
    row["_st_rules"] = rules
    row["_st_reasons"] = list(reasons)
    try:
        now = parse_time(row.get("time_utc")) or utcnow()
        hits, wnotes, wfields = run_free_rules(row.get("mint"), now, {
            "price": row.get("price"), "mcap": row.get("mcap"), "symbol": row.get("symbol")})
        decision, allowed, reasons, rules = merge_free_rules(
            row, decision, allowed, reasons, rules, hits, wnotes, wfields, mode)
    except Exception as e:     # free-rule lookups must never break a bot run
        row["watch_notes"] = f"free rules error {type(e).__name__}"
    row["decision"] = decision
    row["reasons"] = "; ".join(reasons)
    row["rules"] = rules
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
    st_decision = row.get("_st_decision", row["decision"])
    if st_decision in ("block", "would_block", "allow"):
        keep = {k: row[k] for k in ("bundler_pct", "buys", "unique_buyers", "unique_ratio", "buy_cv",
                                    "same_size_share", "dev_wallet", "dev_coins", "dev_rugs",
                                    "sniper_pct", "insider_pct")}
        flagged = st_decision in ("block", "would_block")
        coins[mint] = dict(keep, t=iso(now), flagged=flagged, rules=row.get("_st_rules", ""),
                           reasons=row.get("_st_reasons", reasons))
    cutoff = now - timedelta(hours=max(CACHE_BLOCK_H, CACHE_DEV_H) + 1)
    cache["coins"] = {k: v for k, v in coins.items() if (parse_time(v.get("t")) or now) > cutoff}
    cache["devs"] = {k: v for k, v in devs.items() if (parse_time(v.get("t")) or now) > cutoff}
    # Keep the watch-rule chart cache that _finish may have written since `cache` was read.
    disk_watch = read_json(CACHE, {}).get("watch")
    if disk_watch:
        cache["watch"] = disk_watch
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


SHADOW_TRACKER_FAIL = "skip_tracker_fail"   # decision for doubler coins skipped because the tracker said fail


def shadow_tracker_fail(bot_name, mint, context=None):
    """Shadow log a coin the doubler skipped for 'tracker fail' (never buys, never blocks).

    Writes one checks.csv row with decision=skip_tracker_fail so the existing
    Skeptic outcomes step fills price_1h / price_6h, max/min and hit_stop40_first.
    Uses only the free tracker-data rules (few_holders, dev_holds, copycat_launch):
    no Solana Tracker calls and no DEX Screener / GeckoTerminal calls. Never raises.
    """
    context = context or {}
    try:
        now = utcnow()
        row = dict(time_utc=iso(now), bot=bot_name, mint=mint or "",
                   symbol=str(context.get("symbol") or (mint or "")[:6]),
                   price=fmt(num(context.get("price")), ".10g"), mcap=fmt(num(context.get("mcap")), ".0f"),
                   api_calls="0", cached="no", mode=current_mode(), decision=SHADOW_TRACKER_FAIL)
        tf = str(context.get("tracker_filter") or "fail").strip()
        tfr = str(context.get("tracker_filter_reason") or "").strip()
        try:
            hits, notes, fields = run_free_rules(mint, now, {"symbol": row["symbol"]}, chart=False)
        except Exception as e:
            hits, notes, fields = [], [f"free rules error {type(e).__name__}"], {}
        row.update({k: v for k, v in fields.items()})
        row["tracker_filter"] = tf
        if tfr:
            row["tracker_filter_reason"] = tfr
        row["rules"] = ";".join(r for r, _ in hits)
        row["watch_rules"] = row["rules"]
        row["reasons"] = "; ".join([f"tracker fail{': ' + tfr if tfr else ''} (shadow, not bought)"]
                                   + [t for _, t in hits] + notes)
        append_check(row)
        return row
    except Exception as e:
        log(f"shadow log skipped for {bot_name} {mint}: {type(e).__name__}")
        return None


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
    write_csv(CHECKS, rows, checks_fields())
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
