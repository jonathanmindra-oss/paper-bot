#!/usr/bin/env python3
"""
paperbot.py - two crypto PAPER-trading bots. Fake money only.

  1) MEMES (copies FOMO's top traders): when 2+ top FOMO traders buy the same
     Solana coin, copy.top's free API sends a "confluence" alert. The bot
     filters those alerts, paper-buys at the live DEX Screener price (with
     FOMO-style fees and slippage) and sells on simple rules: take profit,
     stop loss, time limit, or rug. It also checks every alert's price 1h, 6h
     and 24h later, so you can see whether the signal itself is any good.
  2) COINBASE (trend rules on BTC / ETH / SOL): hold a coin while its 20-day
     average price is above its 50-day average, sit in cash otherwise.
     Scored against simply buying and holding the same coins.

No wallet, no API keys needed, no real orders. It reads public data and
writes CSV logs into the data/ folder. Right before each meme paper buy it asks
skeptic.py (optional SOLANATRACKER_KEY; logs to data_skeptic/); a block is a skip.

Usage:
  python3 paperbot.py all        # what the schedule runs: memes + coinbase + report
  python3 paperbot.py memes
  python3 paperbot.py coinbase
  python3 paperbot.py report
  python3 paperbot.py backtest   # replay the Coinbase trend rules on ~1 year of data
  python3 paperbot.py loop       # run 'all' every 60 s (for an always-on computer)

Settings can be changed below, with environment variables of the same name, or (on
GitHub) with repo Variables of the same name.
"""

import csv
import json
import re
import math
import os
import socket
import statistics
import sys
import time
import traceback
from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import quote, urlencode
from urllib.request import Request, urlopen


# --------------------------------------------------------------------------
# Settings
# --------------------------------------------------------------------------

def _load_repo_variables():
    """GitHub repo Variables arrive as one JSON blob (see the workflow); copy them into the env."""
    try:
        for key, value in json.loads(os.environ.get("PAPERBOT_VARS") or "{}").items():
            os.environ.setdefault(str(key).upper(), str(value))
    except (ValueError, AttributeError):
        pass


_load_repo_variables()


def _env(name, default, cast=float):
    """A setting from the environment ("0.95", "$0.95", "10%" all work); bad values keep the default."""
    value = os.environ.get(name)
    if value is None or value.strip() == "":
        return default
    text = value.strip().replace("$", "").replace(",", "")
    try:
        if text.endswith("%"):
            return cast(float(text[:-1]) / 100)
        return cast(text)
    except ValueError:
        print(f"setting {name}={value!r} isn't a number; using {default}", flush=True)
        return default


DATA_DIR = Path(os.environ.get("PAPERBOT_DATA") or Path(__file__).resolve().parent / "data")

# --- Meme bot: copies FOMO top traders ---
COPYTOP_API = os.environ.get("COPYTOP_API", "https://copy.top/v1")   # free, no key needed
DEX_API = os.environ.get("DEX_API", "https://api.dexscreener.com")
JUP_API = os.environ.get("JUP_API", "https://lite-api.jup.ag")  # free, no key; ~0.5 req/s
MEME_START_BANKROLL = _env("MEME_START_BANKROLL", 100.0)
MEME_BET = _env("MEME_BET", 0.10)                       # 10% of bankroll per coin ($10 to start)
MEME_MAX_OPEN = int(_env("MEME_MAX_OPEN", 5))           # at most 5 coins at once
MEME_MIN_TOP_TRADERS = int(_env("MEME_MIN_TOP_TRADERS", 2))  # alert needs 2+ top traders buying
MEME_MIN_FOMO_BUYERS = int(_env("MEME_MIN_FOMO_BUYERS", 2))  # ...and 2+ of the buyers are FOMO traders
MEME_MIN_STILL_IN = int(_env("MEME_MIN_STILL_IN", 2))   # 2+ top traders still holding
MEME_MIN_BOUGHT_USD = _env("MEME_MIN_BOUGHT_USD", 500.0)  # they put in $500+ combined
MEME_MAX_SOLD_RATIO = _env("MEME_MAX_SOLD_RATIO", 0.5)  # skip if they already sold half of what they bought
MEME_MIN_MCAP = _env("MEME_MIN_MCAP", 50_000.0)
MEME_MAX_MCAP = _env("MEME_MAX_MCAP", 20_000_000.0)
MEME_MIN_LIQUIDITY = _env("MEME_MIN_LIQUIDITY", 20_000.0)
MEME_MAX_ALERT_AGE_MIN = _env("MEME_MAX_ALERT_AGE_MIN", 30.0)
MEME_MAX_COIN_AGE_MIN = _env("MEME_MAX_COIN_AGE_MIN", 30.0)  # skip coins launched more than 30 min ago (0 = off)
MEME_MAX_CHASE = _env("MEME_MAX_CHASE", 0.50)           # skip if it's already up 50%+ since the alert
MEME_TAKE_PROFIT = _env("MEME_TAKE_PROFIT", 1.00)       # sell at +100%
MEME_STOP_LOSS = _env("MEME_STOP_LOSS", 0.40)           # sell at -40%
MEME_MAX_HOURS = _env("MEME_MAX_HOURS", 48.0)           # sell after 2 days no matter what
MEME_COOLDOWN_HOURS = _env("MEME_COOLDOWN_HOURS", 24.0)  # don't buy the same coin twice in a day
MEME_FEE_RATE = _env("MEME_FEE_RATE", 0.005)            # FOMO app fee: mostly 0.5% per trade
MEME_MIN_FEE = _env("MEME_MIN_FEE", 0.0)                # flat minimum fee per trade, if any
MEME_MIN_BUY = _env("MEME_MIN_BUY", 2.0)                # FOMO's minimum purchase
MEME_SLIPPAGE = _env("MEME_SLIPPAGE", 0.01)             # 1% worse price each way
MEME_RUG_LIQUIDITY = _env("MEME_RUG_LIQUIDITY", 1_000.0)  # below this the coin counts as rugged ($0)
MEME_BLOCK_NAMES_DEFAULT = ("elon, musk, trump, nvidia, nvda, tesla, apple, google, amazon, meta, coca, "
                            "cola, coke, openai, chatgpt, grok, spacex, doge, shib, pepe, bonk, wif, gta")


def _block_names(value):
    """Comma-separated words, trimmed and lowercased. Unset or blank = the default list; "off" = none."""
    words = [w.strip().lower() for w in str(value or "").split(",") if w.strip()]
    if not words:
        words = [w.strip().lower() for w in MEME_BLOCK_NAMES_DEFAULT.split(",") if w.strip()]
    return [] if words in (["off"], ["none"]) else words


# skip coins whose DEX Screener symbol or name has one of these as a whole word
MEME_BLOCK_NAMES = _block_names(os.environ.get("MEME_BLOCK_NAMES"))
MEME_YOUNG_MINUTES = _env("MEME_YOUNG_MINUTES", 60.0)          # a coin younger than this (since graduation)...
MEME_YOUNG_MAX_MCAP = _env("MEME_YOUNG_MAX_MCAP", 1_000_000.0)  # ...is skipped above this market cap

# --- Coinbase trend bot ---
COINBASE_API = os.environ.get("COINBASE_API", "https://api.exchange.coinbase.com")
CB_PRODUCTS = [p for p in os.environ.get("CB_PRODUCTS", "BTC-USD,ETH-USD,SOL-USD").split(",") if p]
CB_START_BANKROLL = _env("CB_START_BANKROLL", 50.0)
CB_FAST = int(_env("CB_FAST", 20))
CB_SLOW = int(_env("CB_SLOW", 50))
CB_TARGET_VOL = _env("CB_TARGET_VOL", 0.60)   # shrink a coin's slice if it swings more than 60%/yr
CB_FEE = _env("CB_FEE", 0.009)                # Coinbase Advanced US entry taker fee (0.90%)
CB_SLIPPAGE = _env("CB_SLIPPAGE", 0.0005)

USER_AGENT = "paperbot/1.0 (paper trading; read-only public data)"

MEME_TRADES = DATA_DIR / "meme_trades.csv"
MEME_SIGNALS = DATA_DIR / "meme_signals.csv"
MEME_STATE = DATA_DIR / "meme_state.json"
CB_STATE = DATA_DIR / "coinbase_state.json"
CB_TRADES = DATA_DIR / "coinbase_trades.csv"
CB_EQUITY = DATA_DIR / "coinbase_equity.csv"
REPORT = DATA_DIR / "REPORT.md"
BACKTEST = DATA_DIR / "BACKTEST.md"
STATUS = DATA_DIR / "status.json"

MEME_TRADE_FIELDS = [
    "id", "opened_utc", "symbol", "mint", "alert_id", "fomo_buyers", "top_traders", "bought_usd",
    "mcap_at_alert", "entry_price", "usd_in", "fee_in", "tokens", "liquidity", "status",
    "last_price", "last_price_utc", "best_gain", "low_liq_utc", "exit_reason", "closed_utc", "exit_price",
    "usd_out", "fee_out", "pnl", "hours_held",
]
MEME_SIGNAL_FIELDS = [
    "alert_id", "alert_utc", "seen_utc", "symbol", "mint", "fomo_buyers", "top_traders",
    "still_in", "bought_usd", "sold_usd", "mcap_at_alert", "price_seen", "liquidity_seen",
    "mcap_seen", "decision", "price_1h", "price_6h", "price_24h",
    "jup_trending", "graduated", "minutes_since_graduation", "copycat",
]
CB_TRADE_FIELDS = ["time_utc", "product", "action", "qty", "price", "fee", "usd", "reason", "equity_after"]
CB_EQUITY_FIELDS = ["date_utc", "equity", "buy_and_hold", "cash", "holdings"]
FOLLOWUPS = (("price_1h", 1, 3), ("price_6h", 6, 9), ("price_24h", 24, 30))  # column, from hour, give-up hour


# --------------------------------------------------------------------------
# Small helpers
# --------------------------------------------------------------------------

def utcnow():
    fixed = os.environ.get("PAPERBOT_NOW")  # lets tests freeze the clock
    if fixed:
        return parse_time(fixed)
    return datetime.now(timezone.utc)


def parse_time(text):
    text = str(text).strip().replace("Z", "+00:00")
    dt = datetime.fromisoformat(text)
    return dt if dt.tzinfo else dt.replace(tzinfo=timezone.utc)


def iso(dt):
    return dt.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def log(msg):
    print(msg, flush=True)


def get_json(url, params=None, tries=4, headers=None):
    """GET a URL and parse JSON, retrying on rate limits and server errors."""
    if params:
        url = url + "?" + urlencode(params, doseq=True)
    delay = 2.0
    for attempt in range(tries):
        try:
            h = {"User-Agent": USER_AGENT, "Accept": "application/json"}
            h.update(headers or {})
            with urlopen(Request(url, headers=h), timeout=25) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except HTTPError as e:
            if e.code in (429, 500, 502, 503, 504) and attempt < tries - 1:
                time.sleep(delay)
                delay *= 2
                continue
            raise
        except (URLError, TimeoutError, socket.timeout):
            if attempt < tries - 1:
                time.sleep(delay)
                delay *= 2
                continue
            raise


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


def fnum(x, default=0.0):
    try:
        if x is None or x == "":
            return default
        return float(x)
    except (TypeError, ValueError):
        return default


def money(x):
    return f"{'-' if x < 0 else '+'}${abs(x):.2f}"


def notify(text):
    """Send a Telegram message if TELEGRAM_BOT_TOKEN and TELEGRAM_CHAT_ID are set."""
    token = os.environ.get("TELEGRAM_BOT_TOKEN")
    chat = os.environ.get("TELEGRAM_CHAT_ID")
    if not token or not chat or not text:
        return
    try:
        body = urlencode({"chat_id": chat, "text": text[:3900]}).encode()
        req = Request(f"https://api.telegram.org/bot{token}/sendMessage", data=body,
                      headers={"User-Agent": USER_AGENT})
        urlopen(req, timeout=15).read()
    except Exception as e:  # alerts are optional; never crash the bot over them
        log(f"telegram failed: {e}")


# --------------------------------------------------------------------------
# Meme bot: copy FOMO top traders
# --------------------------------------------------------------------------

def buy_amount(bankroll, cash):
    """USD to put in: MEME_BET of bankroll, floored at MEME_MIN_BUY when cash allows."""
    usd = min(bankroll * MEME_BET, cash)
    if usd < MEME_MIN_BUY <= cash:
        return MEME_MIN_BUY
    return usd


def skeptic_gate(mint, symbol, q):
    """Last check before a paper buy (skeptic.py). None = buy; else a skip reason.

    Never raises: if skeptic.py is missing or errors, the buy goes ahead and the
    problem is logged (skeptic fails open by default).
    """
    bot = {"data": "main", "data_early": "quick"}.get(DATA_DIR.name, DATA_DIR.name)
    try:
        import skeptic
        allowed, reasons, _ = skeptic.check(bot, mint, {
            "symbol": symbol, "price": (q or {}).get("price"), "mcap": (q or {}).get("mcap")})
    except Exception as e:
        log(f"  skeptic: no data (skeptic unavailable: {type(e).__name__}); buy allowed")
        return None
    if allowed:
        return None
    return "skeptic: " + "; ".join(reasons or ["blocked"])


def copytop_alerts(since):
    """Confluence alerts from copy.top (several top traders bought the same coin).

    `since` is an ISO time or the cursor from the previous call. Returns (events, cursor).
    Pages forward if a page comes back full; repeats are removed later by event id.
    """
    headers = {}
    if os.environ.get("COPYTOP_KEY"):       # optional free key: higher rate limit
        headers["Authorization"] = "Bearer " + os.environ["COPYTOP_KEY"]
    events, cursor = [], since
    for _ in range(5):
        params = {"kinds": "confluence", "limit": 40, "min_top_traders": MEME_MIN_TOP_TRADERS}
        if cursor:
            params["since"] = cursor
        try:
            data = get_json(f"{COPYTOP_API}/alerts", params, headers=headers)
        except HTTPError as e:
            if e.code == 400 and "since" in params:   # cursor refused: fall back to the last 15 min
                cursor = None
                continue
            raise
        batch = data.get("events") or []
        events += batch
        new_cursor = data.get("cursor")
        if len(batch) < 40 or not new_cursor or new_cursor == cursor:
            cursor = new_cursor or cursor
            break
        cursor = new_cursor
    return [e for e in events if e.get("kind") == "confluence"], cursor


def dex_prices(mints):
    """Best-liquidity DEX Screener quote per Solana mint.

    Returns (quotes, checked): quotes maps mint -> dict(price, liq, mcap, created, name, symbol);
    checked is every mint DEX Screener answered for (a checked mint with no quote has no pool).
    """
    quotes, checked = {}, set()
    mints = sorted({m for m in mints if m})
    for i in range(0, len(mints), 30):
        chunk = mints[i:i + 30]
        try:
            pairs = get_json(f"{DEX_API}/tokens/v1/solana/{quote(','.join(chunk), safe=',')}")
        except Exception as e:
            log(f"  DEX Screener lookup failed ({e})")
            continue
        checked.update(chunk)
        if isinstance(pairs, dict):
            pairs = pairs.get("pairs") or []
        for p in pairs or []:
            mint = (p.get("baseToken") or {}).get("address")
            price = fnum(p.get("priceUsd"), None)
            if mint not in chunk or not price:
                continue
            liq = fnum((p.get("liquidity") or {}).get("usd"), 0.0)
            mcap = fnum(p.get("marketCap"), 0.0) or fnum(p.get("fdv"), 0.0)
            created = fnum(p.get("pairCreatedAt"), 0.0)
            if created:   # oldest pool for this coin = when it launched
                old = (quotes.get(mint) or {}).get("created") or created
                created = min(created, old)
            if mint not in quotes or liq > quotes[mint]["liq"]:
                base = p.get("baseToken") or {}
                quotes[mint] = dict(price=price, liq=liq, mcap=mcap, created=created,
                                    name=str(base.get("name") or ""), symbol=str(base.get("symbol") or ""))
            elif created:
                quotes[mint]["created"] = min(created, quotes[mint].get("created") or created)
    return quotes, checked


def blocked_name_word(symbol, name, blocked=None):
    """The block-list name that starts a word of the symbol or name (case-insensitive), else None.

    Words are split on anything that isn't a letter or digit, and a word is blocked if it
    starts with a blocked name: "Elon Cat", "$WIF", "ELONMUSK" and "GTA6" match, but
    "dogwifhat" doesn't (wif is in the middle).
    """
    blocked = MEME_BLOCK_NAMES if blocked is None else blocked
    for text in (symbol, name):
        for word in re.split(r"[^a-z0-9]+", str(text or "").lower()):
            for b in blocked:
                if word and b and word.startswith(b):
                    return b
    return None


def young_since_ms(tok, created_ms):
    """Start time (ms epoch) for the 'too big too young' age, and where it came from.

    Jupiter graduatedAt when it has one; otherwise (still bonding, no launchpad, or no
    Jupiter answer) DEX Screener pairCreatedAt. (None, None) if neither is known.
    """
    graduated_at = (tok or {}).get("graduatedAt")
    if graduated_at:
        try:
            if isinstance(graduated_at, (int, float)):
                return float(graduated_at) * (1000 if graduated_at < 1e11 else 1), "jupiter graduatedAt"
            return parse_time(graduated_at).timestamp() * 1000, "jupiter graduatedAt"
        except (ValueError, TypeError):
            pass
    if created_ms:
        return created_ms, "dexscreener pairCreatedAt"
    return None, None


def too_big_too_young(since_ms, mcap, now_ts):
    """True if since_ms is under MEME_YOUNG_MINUTES ago and mcap is over MEME_YOUNG_MAX_MCAP.

    since_ms comes from young_since_ms(); missing means don't skip.
    """
    if not since_ms:
        return False
    return (now_ts * 1000 - since_ms) / 60000 < MEME_YOUNG_MINUTES and mcap > MEME_YOUNG_MAX_MCAP


def meme_fee(usd):
    return max(usd * MEME_FEE_RATE, MEME_MIN_FEE) if usd > 0 else 0.0


def is_fomo_handle(handle):
    return bool(handle) and not str(handle).startswith("pf_")   # "pf_..." are pump.fun wallets


def jup_json(path, params=None):
    """One short Jupiter GET. Returns None on any failure; never raises."""
    url = JUP_API.rstrip("/") + path
    if params:
        url = url + "?" + urlencode(params, doseq=True)
    try:
        h = {"User-Agent": USER_AGENT, "Accept": "application/json"}
        with urlopen(Request(url, headers=h), timeout=5) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except Exception:
        return None


def jup_tokens(mints):
    """Jupiter /tokens/v2/search results by mint. None if any lookup failed; never raises."""
    mints = list(dict.fromkeys(m for m in mints if m))
    found = {}
    try:
        for i in range(0, len(mints), 100):
            if i:
                time.sleep(2)   # keyless cap is about 0.5 requests a second
            chunk = mints[i:i + 100]
            data = jup_json("/tokens/v2/search", {"query": ",".join(chunk)})
            if not isinstance(data, list):
                return None
            for tok in data:
                if isinstance(tok, dict) and tok.get("id") in chunk:
                    found[tok["id"]] = tok
    except Exception:
        return None
    return found


def tag_new_signals(rows, prefetched=None):
    """Fill Jupiter tags on newly logged alerts. Failures leave the tags blank.

    jup_trending: mint is on /tokens/v2/toptrending/1h (one fetch per call).
    graduated: yes if graduatedAt is set, or if there is no launchpad (the coin
    never had a bonding curve, so it is not 'still bonding'). no if a launchpad
    is set and graduatedAt is missing. minutes_since_graduation is from the
    alert time; blank when not graduated or when graduatedAt is unknown.
    prefetched: Jupiter search results by mint from earlier in the run (skips the search).
    """
    for s in rows:
        s.setdefault("jup_trending", "")
        s.setdefault("graduated", "")
        s.setdefault("minutes_since_graduation", "")
    mints = list(dict.fromkeys(s["mint"] for s in rows if s.get("mint")))
    if not mints:
        return
    try:
        trending = jup_json("/tokens/v2/toptrending/1h", {"limit": 100})
        time.sleep(2)   # keyless cap is about 0.5 requests a second
        found = {}
        if prefetched is not None:   # already looked up before the buy decisions
            found, mints = dict(prefetched), []
        for i in range(0, len(mints), 100):
            if i:
                time.sleep(2)
            chunk = mints[i:i + 100]
            data = jup_json("/tokens/v2/search", {"query": ",".join(chunk)})
            if isinstance(data, list):
                for tok in data:
                    if tok.get("id") in chunk:
                        found[tok["id"]] = tok
        trending_ids = {t.get("id") for t in trending} if isinstance(trending, list) else None
        for s in rows:
            mint = s.get("mint")
            if trending_ids is not None and mint:
                s["jup_trending"] = "yes" if mint in trending_ids else "no"
            tok = found.get(mint)
            if not tok:
                continue
            graduated_at, launchpad = tok.get("graduatedAt"), tok.get("launchpad")
            if graduated_at or not launchpad:
                s["graduated"] = "yes"
                if graduated_at:
                    try:
                        at = parse_time(s["alert_utc"]) if s.get("alert_utc") else utcnow()
                        mins = (at - parse_time(graduated_at)).total_seconds() / 60
                        s["minutes_since_graduation"] = f"{mins:.0f}"
                    except (ValueError, TypeError):
                        pass
            else:
                s["graduated"] = "no"
    except Exception as e:
        log(f"  Jupiter tags skipped ({e})")


def tag_copycat_signals(rows, all_signals):
    """Fill copycat tags on the given rows. Failures leave the tags blank.

    copycat is yes if another alert in meme_signals (including rows added in
    this same run) had the same ticker with a different mint, and its alert
    time falls in the 24 hours before this row's alert_utc. Otherwise no.
    Tickers are compared case-insensitively after stripping whitespace.
    Later alerts do not count, so the earlier original stays no.
    """
    for s in rows:
        s.setdefault("copycat", "")
    try:
        for s in rows:
            s["copycat"] = _copycat_value(s, all_signals)
    except Exception as e:
        log(f"  copycat tags skipped ({e})")


def _copycat_value(signal, all_signals):
    try:
        key = (signal.get("symbol") or "").strip().casefold()
        mint = signal.get("mint") or ""
        if not key or not mint or not signal.get("alert_utc"):
            return "no"
        at = parse_time(signal["alert_utc"])
        earliest = at - timedelta(hours=24)
        for other in all_signals:
            if (other.get("symbol") or "").strip().casefold() != key:
                continue
            if (other.get("mint") or "") == mint:
                continue
            other_at = other.get("alert_utc")
            if not other_at:
                continue
            try:
                ot = parse_time(other_at)
            except Exception:
                continue
            if earliest <= ot < at:
                return "yes"
        return "no"
    except Exception:
        return ""


def due_followups(signal, now):
    if not signal.get("price_seen"):
        return []
    age_h = (now - parse_time(signal["seen_utc"])).total_seconds() / 3600
    return [(col, lo, hi) for col, lo, hi in FOLLOWUPS if not signal.get(col) and age_h >= lo]


def close_meme(t, price, reason, now):
    fill = price * (1 - MEME_SLIPPAGE)
    gross = fnum(t["tokens"]) * fill
    fee = min(meme_fee(gross), gross)
    usd_out = gross - fee
    pnl = usd_out - fnum(t["usd_in"])
    hours = (now - parse_time(t["opened_utc"])).total_seconds() / 3600
    t.update(status="closed", exit_reason=reason, closed_utc=iso(now), exit_price=f"{price:.10g}",
             usd_out=f"{usd_out:.2f}", fee_out=f"{fee:.2f}", pnl=f"{pnl:.2f}", hours_held=f"{hours:.1f}")
    return f"PAPER SELL {t['symbol']}: {reason}, P&L {pnl:+.2f}"


def run_memes():
    now = utcnow()
    trades = read_csv(MEME_TRADES)
    signals = read_csv(MEME_SIGNALS)
    state = json.loads(MEME_STATE.read_text()) if MEME_STATE.exists() else {}
    seen = {s["alert_id"] for s in signals}
    news = []

    # 1) new alerts since the last run (2 min overlap; at most 30 min back)
    since = now - timedelta(minutes=30)
    if state.get("cursor"):
        try:
            since = max(since, parse_time(state["cursor"]) - timedelta(minutes=2))
        except ValueError:
            pass
    events, cursor = copytop_alerts(iso(since))
    fresh, weak, ignored = [], [], {}
    for e in events:
        eid = e.get("id") or f"{e.get('token')}|{e.get('at')}"
        if eid in seen:
            continue
        fomo = [b for b in (e.get("buyers") or []) if is_fomo_handle(b)]
        if e.get("chain") != "solana" or not e.get("token"):
            why = "not Solana"
        elif "buyers" not in e:
            why = "no buyer list"
        elif len(fomo) < MEME_MIN_FOMO_BUYERS:
            weak.append((eid, e, fomo))
            seen.add(eid)
            continue
        else:
            fresh.append((eid, e, fomo))
            seen.add(eid)
            continue
        ignored[why] = ignored.get(why, 0) + 1

    # 2) one batch of prices for new alerts, open positions and alert follow-ups
    open_t = [t for t in trades if t["status"] == "open"]
    due = [s for s in signals if due_followups(s, now)]
    quotes, checked = dex_prices([e["token"] for _, e, _ in fresh + weak] + [t["mint"] for t in open_t]
                                 + [s["mint"] for s in due])

    # 3) exits
    for t in open_t:
        q = quotes.get(t["mint"])
        hours = (now - parse_time(t["opened_utc"])).total_seconds() / 3600
        if q and q["liq"] < MEME_RUG_LIQUIDITY:
            # liquidity gone. Wait one more check 10+ min later: a pump.fun coin moving to its
            # new pool can look like this for a minute.
            if not t.get("low_liq_utc"):
                t["low_liq_utc"] = iso(now)
            elif now - parse_time(t["low_liq_utc"]) >= timedelta(minutes=10):
                news.append(close_meme(t, 0.0, "rugged (liquidity gone)", now))
        elif q:
            t["low_liq_utc"] = ""
            gain = q["price"] / fnum(t["entry_price"]) - 1
            t.update(last_price=f"{q['price']:.10g}", last_price_utc=iso(now),
                     best_gain=f"{max(fnum(t['best_gain'], -1.0), gain):.4f}")
            if gain >= MEME_TAKE_PROFIT:
                news.append(close_meme(t, q["price"], f"take profit ({gain:+.0%})", now))
            elif gain <= -MEME_STOP_LOSS:
                news.append(close_meme(t, q["price"], f"stop loss ({gain:+.0%})", now))
            elif hours >= MEME_MAX_HOURS:
                news.append(close_meme(t, q["price"], f"time limit ({gain:+.0%})", now))
        else:
            last = parse_time(t.get("last_price_utc") or t["opened_utc"])
            if t["mint"] in checked and now - last > timedelta(hours=6):
                news.append(close_meme(t, 0.0, "rugged (no pool for 6h)", now))
            elif hours >= MEME_MAX_HOURS + 6 and t.get("last_price"):
                news.append(close_meme(t, fnum(t["last_price"]), "time limit (stale price)", now))

    # 4) entries
    new_signals = []
    realized = sum(fnum(t["pnl"]) for t in trades if t["status"] == "closed")
    bankroll = MEME_START_BANKROLL + realized
    holding = {t["mint"] for t in trades if t["status"] == "open"}
    cash = bankroll - sum(fnum(t["usd_in"]) for t in trades if t["status"] == "open")
    last_buy = {}
    for t in trades:
        last_buy[t["mint"]] = max(last_buy.get(t["mint"], datetime.min.replace(tzinfo=timezone.utc)),
                                  parse_time(t["opened_utc"]))
    # Jupiter graduation times for the 'too big too young' rule (reused for the tags below).
    jup_found = jup_tokens([e["token"] for _, e, _ in fresh + weak]) if fresh else None
    for eid, e, fomo in sorted(fresh, key=lambda x: x[1].get("at") or ""):
        mint, sym = e["token"], (e.get("symbol") or e["token"][:6])
        at = parse_time(e["at"]) if e.get("at") else now
        age_min = (now - at).total_seconds() / 60
        top = int(fnum(e.get("topTraders")))
        still = int(fnum(e.get("topStillIn"), top))     # if the field is missing, don't filter on it
        bought, sold, mcap = fnum(e.get("boughtUsd")), fnum(e.get("soldUsd")), fnum(e.get("mcap"))
        q = quotes.get(mint)
        mcap_now = (q["mcap"] if q else 0.0) or mcap
        if still < MEME_MIN_STILL_IN:
            reason = f"only {still} top traders still holding"
        elif bought < MEME_MIN_BOUGHT_USD:
            reason = f"top traders only bought ${bought:,.0f}"
        elif sold > bought * MEME_MAX_SOLD_RATIO:
            reason = "top traders already selling"
        elif age_min > MEME_MAX_ALERT_AGE_MIN:
            reason = f"alert is {age_min:.0f} min old"
        elif not q:
            reason = "no DEX Screener price yet"
        elif q["liq"] < MEME_MIN_LIQUIDITY:
            reason = f"liquidity only ${q['liq']:,.0f}"
        elif not (MEME_MIN_MCAP <= mcap_now <= MEME_MAX_MCAP):
            reason = f"market cap ${mcap_now:,.0f} outside range"
        elif MEME_MAX_COIN_AGE_MIN > 0 and not q.get("created"):
            reason = "coin launch time unknown"
        elif MEME_MAX_COIN_AGE_MIN > 0 and (now.timestamp() * 1000 - q["created"]) / 60000 > MEME_MAX_COIN_AGE_MIN:
            reason = f"coin is {(now.timestamp() * 1000 - q['created']) / 60000:.0f} min old"
        elif blocked_name_word(q.get("symbol"), q.get("name")):
            reason = f"big-name copycat ({blocked_name_word(q.get('symbol'), q.get('name'))})"
        elif too_big_too_young(young_since_ms((jup_found or {}).get(mint), q.get("created"))[0],
                               mcap_now, now.timestamp()):
            reason = "too big too young"
        elif mcap and q["mcap"] and q["mcap"] > mcap * (1 + MEME_MAX_CHASE):
            reason = f"already up {q['mcap'] / mcap - 1:.0%} since the alert"
        elif mint in holding:
            reason = "already holding it"
        elif mint in last_buy and now - last_buy[mint] < timedelta(hours=MEME_COOLDOWN_HOURS):
            reason = "bought it recently"
        elif len(holding) >= MEME_MAX_OPEN:
            reason = f"already holding {MEME_MAX_OPEN} coins"
        elif cash < MEME_MIN_BUY:
            reason = f"bet ${min(bankroll * MEME_BET, cash):.2f} is under the ${MEME_MIN_BUY:g} minimum buy"
        else:
            reason = None
        if reason is None:
            reason = skeptic_gate(mint, sym, q)   # all buy rules passed; skeptic gets the last word
        if reason is None:
            usd = buy_amount(bankroll, cash)
            fee = meme_fee(usd)
            entry = q["price"] * (1 + MEME_SLIPPAGE)
            trades.append(dict(
                id=f"{mint}|{iso(now)}", opened_utc=iso(now), symbol=sym, mint=mint, alert_id=eid,
                fomo_buyers=" ".join(fomo), top_traders=str(top), bought_usd=f"{bought:.0f}",
                mcap_at_alert=f"{mcap:.0f}", entry_price=f"{entry:.10g}", usd_in=f"{usd:.2f}",
                fee_in=f"{fee:.2f}", tokens=f"{(usd - fee) / entry:.6f}", liquidity=f"{q['liq']:.0f}",
                status="open", last_price=f"{q['price']:.10g}", last_price_utc=iso(now), best_gain="0", low_liq_utc="",
                exit_reason="", closed_utc="", exit_price="", usd_out="", fee_out="", pnl="", hours_held=""))
            holding.add(mint)
            last_buy[mint] = now
            cash -= usd
            news.append(f"PAPER BUY {sym} ${usd:.2f} @ ${q['price']:.8g} | FOMO traders: {', '.join(fomo[:3])}"
                        f" | mcap ${q['mcap']:,.0f}")
        signals.append(dict(
            alert_id=eid, alert_utc=iso(at), seen_utc=iso(now), symbol=sym, mint=mint,
            fomo_buyers=" ".join(fomo), top_traders=str(top), still_in=str(still),
            bought_usd=f"{bought:.0f}", sold_usd=f"{sold:.0f}", mcap_at_alert=f"{mcap:.0f}",
            price_seen=f"{q['price']:.10g}" if q else "", liquidity_seen=f"{q['liq']:.0f}" if q else "",
            mcap_seen=f"{q['mcap']:.0f}" if q else "", decision="BOUGHT" if reason is None else "skip: " + reason,
            price_1h="", price_6h="", price_24h="",
            jup_trending="", graduated="", minutes_since_graduation="", copycat=""))
        new_signals.append(signals[-1])

    # Log under-N FOMO-trader alerts for the scorecard, but never send them down the buy path.
    under_skip = f"under {MEME_MIN_FOMO_BUYERS} FOMO traders"
    n_weak_logged = n_weak_small = 0
    for eid, e, fomo in sorted(weak, key=lambda x: x[1].get("at") or ""):
        mint, sym = e["token"], (e.get("symbol") or e["token"][:6])
        at = parse_time(e["at"]) if e.get("at") else now
        top = int(fnum(e.get("topTraders")))
        still = int(fnum(e.get("topStillIn"), top))
        bought, sold, mcap = fnum(e.get("boughtUsd")), fnum(e.get("soldUsd")), fnum(e.get("mcap"))
        q = quotes.get(mint)
        # Only log coins the same size the bot would buy (no DEX Screener quote = not logged).
        if not q or q["liq"] < MEME_MIN_LIQUIDITY or not (MEME_MIN_MCAP <= q["mcap"] <= MEME_MAX_MCAP):
            n_weak_small += 1
            continue
        n_weak_logged += 1
        signals.append(dict(
            alert_id=eid, alert_utc=iso(at), seen_utc=iso(now), symbol=sym, mint=mint,
            fomo_buyers=" ".join(fomo), top_traders=str(top), still_in=str(still),
            bought_usd=f"{bought:.0f}", sold_usd=f"{sold:.0f}", mcap_at_alert=f"{mcap:.0f}",
            price_seen=f"{q['price']:.10g}", liquidity_seen=f"{q['liq']:.0f}",
            mcap_seen=f"{q['mcap']:.0f}", decision="skip: " + under_skip,
            price_1h="", price_6h="", price_24h="",
            jup_trending="", graduated="", minutes_since_graduation="", copycat=""))
        new_signals.append(signals[-1])

    try:
        tag_new_signals(new_signals, jup_found)
    except Exception as e:   # tagging must never stop the bot
        log(f"  Jupiter tags skipped ({e})")
    try:
        # New rows, plus any older rows still missing the tag (blank only; never overwrite).
        tag_copycat_signals(
            [s for s in signals if s.get("copycat") not in ("yes", "no")], signals)
    except Exception as e:
        log(f"  copycat tags skipped ({e})")

    # 5) follow-ups: what did each alert's coin do 1h / 6h / 24h after the bot saw it?
    for s in due:
        age_h = (now - parse_time(s["seen_utc"])).total_seconds() / 3600
        for col, lo, hi in due_followups(s, now):
            q = quotes.get(s["mint"])
            if age_h > hi:
                s[col] = "n/a"                # the bot wasn't running in that window
            elif q and q["liq"] >= MEME_RUG_LIQUIDITY:
                s[col] = f"{q['price']:.10g}"
            elif s["mint"] in checked and age_h >= lo + 0.25:
                s[col] = "0"                  # pool gone or empty for 15+ min: counts as a total loss

    write_csv(MEME_TRADES, trades, MEME_TRADE_FIELDS)
    write_csv(MEME_SIGNALS, signals, MEME_SIGNAL_FIELDS)
    state["cursor"] = cursor or iso(now)
    MEME_STATE.write_text(json.dumps(state))
    other = ", ".join(f"{v} {k}" for k, v in sorted(ignored.items())) or "none"
    log(f"[memes] {len(fresh)} new FOMO alerts, {n_weak_logged} {under_skip} logged "
        f"({n_weak_small} too small or no price, not logged) (ignored: {other}), "
        f"{sum(t['status'] == 'open' for t in trades)} open, bankroll ${bankroll:.2f}")
    for n in news:
        log("  " + n)
    return news


# --------------------------------------------------------------------------
# Coinbase trend bot
# --------------------------------------------------------------------------

def coinbase_candles(product, granularity):
    """Return candles oldest-first as (start_ts, open, high, low, close)."""
    raw = get_json(f"{COINBASE_API}/products/{product}/candles", {"granularity": granularity})
    # Coinbase rows are [time, low, high, open, close, volume], newest first
    rows = {int(c[0]): (int(c[0]), float(c[3]), float(c[2]), float(c[1]), float(c[4])) for c in raw}
    return [rows[t] for t in sorted(rows)]


def completed(candles, seconds, now_ts):
    """Drop the candle that is still forming."""
    return [c for c in candles if c[0] + seconds <= now_ts]


def coinbase_price(product, fallback=None):
    try:
        return float(get_json(f"{COINBASE_API}/products/{product}/ticker")["price"])
    except Exception as e:
        log(f"  ticker failed for {product} ({e}); using last candle")
        return fallback


def ema_series(values, n):
    k = 2.0 / (n + 1)
    out, e = [], None
    for v in values:
        e = v if e is None else v * k + e * (1 - k)
        out.append(e)
    return out


def trend_up(closes):
    """True when the fast average is above the slow one (None = not enough data)."""
    if len(closes) < CB_SLOW + 10:
        return None
    return ema_series(closes, CB_FAST)[-1] > ema_series(closes, CB_SLOW)[-1]


def annual_vol(closes, days=30):
    rets = [math.log(b / a) for a, b in zip(closes[-days - 1:], closes[-days:]) if a > 0 and b > 0]
    if len(rets) < 10:
        return None
    mean = sum(rets) / len(rets)
    var = sum((r - mean) ** 2 for r in rets) / (len(rets) - 1)
    return math.sqrt(var * 365)


def target_weight(vol):
    w = 1.0 / len(CB_PRODUCTS)
    if vol and vol > CB_TARGET_VOL:
        w *= CB_TARGET_VOL / vol
    return w


def paper_buy(state, product, usd, price):
    px = price * (1 + CB_SLIPPAGE)
    fee = usd * CB_FEE
    qty = (usd - fee) / px
    state["cash"] -= usd
    state["positions"][product] = state["positions"].get(product, 0.0) + qty
    return qty, px, fee


def paper_sell(state, product, price):
    qty = state["positions"].get(product, 0.0)
    px = price * (1 - CB_SLIPPAGE)
    gross = qty * px
    fee = gross * CB_FEE
    state["cash"] += gross - fee
    state["positions"][product] = 0.0
    return qty, px, fee, gross - fee


def run_coinbase():
    now = utcnow()
    today = now.date().isoformat()
    closes, prices = {}, {}
    for p in CB_PRODUCTS:
        daily = completed(coinbase_candles(p, 86400), 86400, now.timestamp())
        closes[p] = [c[4] for c in daily]
        prices[p] = coinbase_price(p, fallback=closes[p][-1] if closes[p] else None)
        if not prices[p]:
            raise RuntimeError(f"no price for {p}")

    state = json.loads(CB_STATE.read_text()) if CB_STATE.exists() else None
    trades = read_csv(CB_TRADES)
    news = []
    if state is None:
        state = dict(start_utc=iso(now), start_bankroll=CB_START_BANKROLL, cash=CB_START_BANKROLL,
                     positions={p: 0.0 for p in CB_PRODUCTS}, last_signal_day="", benchmark={})
        # benchmark: put the same starting money into an equal mix and never touch it
        bench = dict(cash=CB_START_BANKROLL, positions={})
        for p in CB_PRODUCTS:
            paper_buy(bench, p, CB_START_BANKROLL / len(CB_PRODUCTS), prices[p])
        state["benchmark"] = bench["positions"]
        log(f"[coinbase] started paper account with ${CB_START_BANKROLL:.2f}")

    def equity():
        return state["cash"] + sum(q * prices[p] for p, q in state["positions"].items() if p in prices)

    if state.get("last_signal_day") != today:
        for p in CB_PRODUCTS:
            up = trend_up(closes[p])
            held = state["positions"].get(p, 0.0) > 0
            if up and not held:
                usd = min(equity() * target_weight(annual_vol(closes[p])), state["cash"])
                if usd >= 1.0:
                    qty, px, fee = paper_buy(state, p, usd, prices[p])
                    trades.append(dict(time_utc=iso(now), product=p, action="BUY", qty=f"{qty:.8f}",
                                       price=f"{px:.4f}", fee=f"{fee:.4f}", usd=f"{usd:.2f}",
                                       reason=f"{CB_FAST}d avg crossed above {CB_SLOW}d avg",
                                       equity_after=f"{equity():.2f}"))
                    news.append(f"PAPER BUY {p} ${usd:.2f} @ {px:,.2f}")
            elif up is False and held:
                qty, px, fee, got = paper_sell(state, p, prices[p])
                trades.append(dict(time_utc=iso(now), product=p, action="SELL", qty=f"{qty:.8f}",
                                   price=f"{px:.4f}", fee=f"{fee:.4f}", usd=f"{got:.2f}",
                                   reason=f"{CB_FAST}d avg fell below {CB_SLOW}d avg",
                                   equity_after=f"{equity():.2f}"))
                news.append(f"PAPER SELL {p} ${got:.2f} @ {px:,.2f}")
        state["last_signal_day"] = today

    eq = equity()
    bench_eq = sum(q * prices[p] for p, q in state["benchmark"].items() if p in prices)
    rows = [r for r in read_csv(CB_EQUITY) if r["date_utc"] != today]
    rows.append(dict(date_utc=today, equity=f"{eq:.2f}", buy_and_hold=f"{bench_eq:.2f}",
                     cash=f"{state['cash']:.2f}",
                     holdings=";".join(f"{p}:{q:.8f}" for p, q in state["positions"].items() if q > 0)))
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    CB_STATE.write_text(json.dumps(state, indent=1))
    write_csv(CB_TRADES, trades, CB_TRADE_FIELDS)
    write_csv(CB_EQUITY, rows, CB_EQUITY_FIELDS)
    log(f"[coinbase] equity ${eq:.2f} vs buy-and-hold ${bench_eq:.2f}")
    for n in news:
        log("  " + n)
    return news


def run_backtest(daily=None):
    """Replay the trend rules on the daily candles Coinbase returns (~350 days)."""
    now = utcnow()
    if daily is None:
        daily = {p: completed(coinbase_candles(p, 86400), 86400, now.timestamp()) for p in CB_PRODUCTS}
    common = sorted(set.intersection(*(set(c[0] for c in daily[p]) for p in CB_PRODUCTS)))
    bar = {p: {c[0]: c for c in daily[p]} for p in CB_PRODUCTS}
    opens = {p: [bar[p][t][1] for t in common] for p in CB_PRODUCTS}
    closes = {p: [bar[p][t][4] for t in common] for p in CB_PRODUCTS}
    fast = {p: ema_series(closes[p], CB_FAST) for p in CB_PRODUCTS}
    slow = {p: ema_series(closes[p], CB_SLOW) for p in CB_PRODUCTS}
    start = CB_SLOW + 10
    if len(common) < start + 30:
        raise RuntimeError("not enough history for a backtest")

    state = dict(cash=CB_START_BANKROLL, positions={p: 0.0 for p in CB_PRODUCTS})
    bench = dict(cash=CB_START_BANKROLL, positions={})
    for p in CB_PRODUCTS:
        paper_buy(bench, p, CB_START_BANKROLL / len(CB_PRODUCTS), opens[p][start + 1])
    curve, bcurve, n_trades, days_in = [], [], 0, 0
    for i in range(start, len(common) - 1):
        nxt = {p: opens[p][i + 1] for p in CB_PRODUCTS}      # act at the next day's open

        def eq(prices):
            return state["cash"] + sum(q * prices[p] for p, q in state["positions"].items())

        for p in CB_PRODUCTS:
            up = fast[p][i] > slow[p][i]
            held = state["positions"][p] > 0
            if up and not held:
                usd = min(eq(nxt) * target_weight(annual_vol(closes[p][:i + 1])), state["cash"])
                if usd >= 1.0:
                    paper_buy(state, p, usd, nxt[p])
                    n_trades += 1
            elif not up and held:
                paper_sell(state, p, nxt[p])
                n_trades += 1
        close_px = {p: closes[p][i + 1] for p in CB_PRODUCTS}
        curve.append(eq(close_px))
        bcurve.append(sum(q * close_px[p] for p, q in bench["positions"].items()))
        days_in += any(q > 0 for q in state["positions"].values())

    def max_drawdown(xs):
        peak, worst = xs[0], 0.0
        for x in xs:
            peak = max(peak, x)
            worst = min(worst, x / peak - 1)
        return worst

    first = datetime.fromtimestamp(common[start + 1], timezone.utc).date()
    last = datetime.fromtimestamp(common[-1], timezone.utc).date()
    res = dict(first=str(first), last=str(last), days=len(curve), trades=n_trades,
               end=curve[-1], bench_end=bcurve[-1], ret=curve[-1] / CB_START_BANKROLL - 1,
               bench_ret=bcurve[-1] / CB_START_BANKROLL - 1, dd=max_drawdown(curve),
               bench_dd=max_drawdown(bcurve), time_in=days_in / len(curve))
    text = (
        "# Coinbase trend rules - backtest\n\n"
        f"Run on: {now.date().isoformat()}\n\n"
        f"Period: {res['first']} to {res['last']} ({res['days']} days), "
        f"${CB_START_BANKROLL:.0f} start, {CB_FEE * 100:.2f}% fee per trade.\n\n"
        "| | Trend rules | Buy and hold |\n|---|---|---|\n"
        f"| End value | ${res['end']:.2f} | ${res['bench_end']:.2f} |\n"
        f"| Return | {res['ret']:+.1%} | {res['bench_ret']:+.1%} |\n"
        f"| Worst drop from a high | {res['dd']:.1%} | {res['bench_dd']:.1%} |\n"
        f"| Trades | {res['trades']} | {len(CB_PRODUCTS)} |\n"
        f"| Days holding any coin | {res['time_in']:.0%} | 100% |\n\n"
        "One year of history is a small sample: it shows how the rules behave, not that they work.\n"
    )
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    BACKTEST.write_text(text)
    log(text)
    return res


# --------------------------------------------------------------------------
# Scoreboard
# --------------------------------------------------------------------------

def signal_returns(signals, col):
    out = []
    for s in signals:
        p0, p1 = fnum(s.get("price_seen"), None), s.get(col)
        if p0 and p1 not in (None, "", "n/a"):
            out.append(fnum(p1) / p0 - 1)
    return out


def skip_reason_key(decision):
    """Group skip reasons so 'coin is 588 min old' and 'coin is 34 min old' are one row."""
    text = str(decision or "")
    if not text.startswith("skip: "):
        return None
    body = text[6:]
    body = re.sub(r"\$[\d,]+(?:\.\d+)?", "$…", body)
    body = re.sub(r"\d+(?:\.\d+)?%", "…%", body)
    body = re.sub(r"\d+(?:\.\d+)?", "…", body)
    body = re.sub(r"^big-name copycat \(.*\)$", "big-name copycat (…)", body)
    return "skip: " + body


def save_status(bot, error=None):
    """Remember each bot's last run so the report can flag a bot that keeps failing."""
    try:
        st = json.loads(STATUS.read_text()) if STATUS.exists() else {}
    except ValueError:
        st = {}
    entry = st.setdefault(bot, {})
    if error:
        entry.update(ok=False, last_error=error[:300], last_error_utc=iso(utcnow()))
    else:
        entry.update(ok=True, last_ok_utc=iso(utcnow()))
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    STATUS.write_text(json.dumps(st, indent=1))


def build_report():
    now = utcnow()
    lines = [f"# Paper-trading scoreboard\n\nUpdated {now.strftime('%Y-%m-%d %H:%M')} UTC. Fake money only.\n"]
    try:
        status = json.loads(STATUS.read_text()) if STATUS.exists() else {}
    except ValueError:
        status = {}
    for bot, st in sorted(status.items()):
        if not st.get("ok", True):
            when = st.get("last_error_utc", "?")[:16].replace("T", " ")
            good = st.get("last_ok_utc", "never")[:16].replace("T", " ")
            lines.append(f"**Problem: the {bot} bot failed on its last run ({when} UTC): "
                         f"{st.get('last_error', '?')}. Last good run: {good}.**\n")

    # --- memes ---
    trades = read_csv(MEME_TRADES)
    done = [t for t in trades if t["status"] == "closed"]
    open_t = [t for t in trades if t["status"] == "open"]
    pnl = sum(fnum(t["pnl"]) for t in done)
    wins = [t for t in done if fnum(t["pnl"]) > 0]
    losses = [t for t in done if fnum(t["pnl"]) <= 0]
    cash = MEME_START_BANKROLL + pnl - sum(fnum(t["usd_in"]) for t in open_t)
    open_value = sum(fnum(t["tokens"]) * fnum(t["last_price"]) for t in open_t)
    value = cash + open_value
    lines.append("## Meme coins (copying FOMO top traders)\n")
    lines.append(f"- Account value: ${value:.2f} ({value / MEME_START_BANKROLL - 1:+.1%}) = "
                 f"cash ${cash:.2f} + open coins ${open_value:.2f} (started ${MEME_START_BANKROLL:.2f})")
    lines.append(f"- Closed trades: {len(done)} | wins {len(wins)} | open {len(open_t)}")
    if done:
        avg_win = statistics.mean([fnum(t["pnl"]) for t in wins]) if wins else 0.0
        avg_loss = statistics.mean([fnum(t["pnl"]) for t in losses]) if losses else 0.0
        best = max(fnum(t["pnl"]) for t in done)
        lines.append(f"- Profit: {money(pnl)} | average win {money(avg_win)} | average loss {money(avg_loss)}")
        lines.append(f"- Profit without the single best trade: {money(pnl - best)}")
        reasons = {}
        for t in done:
            key = t["exit_reason"].split(" (")[0]
            reasons[key] = reasons.get(key, 0) + 1
        lines.append("- How trades ended: " + ", ".join(f"{k} {v}" for k, v in sorted(reasons.items())))
    if open_t:
        lines.append("\n| Holding | Bought (UTC) | In | Now |\n|---|---|---|---|")
        for t in open_t:
            g = fnum(t["last_price"]) / fnum(t["entry_price"], 1) - 1 if t.get("last_price") else 0
            lines.append(f"| {t['symbol']} | {t['opened_utc'][5:16].replace('T', ' ')} | ${fnum(t['usd_in']):.2f} | {g:+.0%} |")
    if done:
        lines.append("\n| Sold (UTC) | Coin | P&L | Why |\n|---|---|---|---|")
        for t in done[-10:]:
            lines.append(f"| {t['closed_utc'][5:16].replace('T', ' ')} | {t['symbol']} | {money(fnum(t['pnl']))} | {t['exit_reason']} |")

    signals = read_csv(MEME_SIGNALS)
    if signals:
        under_skip_decision = f"skip: under {MEME_MIN_FOMO_BUYERS} FOMO traders"
        scored = [s for s in signals if s.get("decision") != under_skip_decision]
        n_under = len(signals) - len(scored)
        bought = [s for s in scored if s["decision"] == "BOUGHT"]
        note = (f"; {n_under} '{under_skip_decision}' left out of this table and the Jupiter tags "
                "so earlier numbers stay comparable" if n_under else "")
        lines.append(f"\n**Alert scorecard** ({len(scored)} FOMO alerts logged, {len(bought)} bought{note}). "
                     "Price change after the bot saw each alert, before fees:\n")
        lines.append("| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |\n"
                     "|---|---|---|---|---|---|---|")
        for col, label in (("price_1h", "1 hour"), ("price_6h", "6 hours"), ("price_24h", "24 hours")):
            r = signal_returns(scored, col)
            rb = signal_returns(bought, col)
            rs = signal_returns([s for s in scored if s["decision"] != "BOUGHT"], col)
            if r:
                lines.append(f"| {label} | {len(r)} | {statistics.mean(r):+.0%} | {statistics.median(r):+.0%} | "
                             f"{sum(x > 0 for x in r) / len(r):.0%} | "
                             f"{(f'{statistics.mean(rb):+.0%}' if rb else '-')} | "
                             f"{(f'{statistics.mean(rs):+.0%}' if rs else '-')} |")
        bet = MEME_START_BANKROLL * MEME_BET
        cost = 2 * meme_fee(bet) / bet + 2 * MEME_SLIPPAGE
        lines.append(f"\nFees + slippage on a ${bet:.0f} paper trade cost about {cost:.0%} round trip, so alerts "
                     "need to beat that. If the average is up but the median is down, a few big winners are "
                     "carrying it and most alerts lose.")

        n_tr_blank = sum(1 for s in scored if s.get("jup_trending") not in ("yes", "no"))
        n_gr_blank = sum(1 for s in scored if s.get("graduated") not in ("yes", "no"))
        lines.append(f"\n**Jupiter tags** (same price-change math, also leaving out "
                     f"'{under_skip_decision}'). Left out: {n_tr_blank} alerts with no "
                     f"trending tag, {n_gr_blank} with no graduation tag. Graduated includes coins that "
                     "never had a launchpad / bonding curve.\n")
        lines.append("| After | Group | Alerts | Average | Median | Went up |\n"
                     "|---|---|---|---|---|---|")
        groups = (("jup_trending", "yes", "Trending"), ("jup_trending", "no", "Not trending"),
                  ("graduated", "yes", "Graduated"), ("graduated", "no", "Still bonding"))
        for col, label in (("price_1h", "1 hour"), ("price_6h", "6 hours"), ("price_24h", "24 hours")):
            for key, val, gname in groups:
                r = signal_returns([s for s in scored if s.get(key) == val], col)
                if r:
                    lines.append(f"| {label} | {gname} | {len(r)} | {statistics.mean(r):+.0%} | "
                                 f"{statistics.median(r):+.0%} | {sum(x > 0 for x in r) / len(r):.0%} |")
                else:
                    lines.append(f"| {label} | {gname} | 0 | - | - | - |")

        n_cc_blank = sum(1 for s in scored if s.get("copycat") not in ("yes", "no"))
        lines.append(f"\n**Copycat tags** (same price-change math, also leaving out "
                     f"'{under_skip_decision}'). Left out: {n_cc_blank} alerts with no "
                     f"copycat tag. A coin is a copycat if another alert in the 24 hours "
                     f"before it used the same ticker with a different mint; the earlier "
                     f"original stays no, because that later same-ticker alert had not "
                     f"happened yet.\n")
        lines.append("| After | Group | Alerts | Average | Median | Went up |\n"
                     "|---|---|---|---|---|---|")
        for col, label in (("price_1h", "1 hour"), ("price_6h", "6 hours"), ("price_24h", "24 hours")):
            for val, gname in (("yes", "Copycat"), ("no", "Not copycat")):
                r = signal_returns([s for s in scored if s.get("copycat") == val], col)
                if r:
                    lines.append(f"| {label} | {gname} | {len(r)} | {statistics.mean(r):+.0%} | "
                                 f"{statistics.median(r):+.0%} | {sum(x > 0 for x in r) / len(r):.0%} |")
                else:
                    lines.append(f"| {label} | {gname} | 0 | - | - | - |")

        skips = [s for s in signals if str(s.get("decision") or "").startswith("skip: ")]
        if skips:
            by_reason = {}
            for s in skips:
                by_reason.setdefault(skip_reason_key(s["decision"]), []).append(s)
            lines.append("\n**Skipped alerts by reason** (same price-change math; reasons with changing "
                         "numbers are grouped).\n")
            lines.append("| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |\n"
                         "|---|---|---|---|---|---|---|---|")

            def _skip_cols(rows, col):
                r = signal_returns(rows, col)
                return (f"{statistics.mean(r):+.0%}", f"{statistics.median(r):+.0%}") if r else ("-", "-")

            for key, rows in sorted(by_reason.items(), key=lambda kv: (-len(kv[1]), kv[0] or "")):
                a1, m1 = _skip_cols(rows, "price_1h")
                a6, m6 = _skip_cols(rows, "price_6h")
                a24, m24 = _skip_cols(rows, "price_24h")
                lines.append(f"| {key} | {len(rows)} | {a1} | {m1} | {a6} | {m6} | {a24} | {m24} |")

    # --- coinbase ---
    lines.append("\n## Coinbase trend rules\n")
    if CB_STATE.exists():
        eq_rows = read_csv(CB_EQUITY)
        st = json.loads(CB_STATE.read_text())
        if eq_rows:
            last = eq_rows[-1]
            e, b = fnum(last["equity"]), fnum(last["buy_and_hold"])
            lines.append(f"- Started {st['start_utc'][:10]} with ${st['start_bankroll']:.2f}")
            lines.append(f"- Trend rules: ${e:.2f} ({e / st['start_bankroll'] - 1:+.1%})")
            lines.append(f"- Buy and hold: ${b:.2f} ({b / st['start_bankroll'] - 1:+.1%})")
            lines.append(f"- Holding: {last['holdings'] or 'cash only'}")
        cbt = read_csv(CB_TRADES)
        if cbt:
            lines.append("\n| Time (UTC) | Action | Coin | USD | Price |\n|---|---|---|---|---|")
            for t in cbt[-10:]:
                lines.append(f"| {t['time_utc'][:16].replace('T', ' ')} | {t['action']} | {t['product']} | ${fnum(t['usd']):.2f} | {fnum(t['price']):,.2f} |")
    else:
        lines.append("- Not started yet.")
    if BACKTEST.exists():
        lines.append("\nLast year's replay of the trend rules: see BACKTEST.md")
    text = "\n".join(lines) + "\n"
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    REPORT.write_text(text)
    return text


# --------------------------------------------------------------------------

def main(argv):
    cmd = argv[1] if len(argv) > 1 else "all"
    if cmd == "loop":
        seconds = int(_env("LOOP_SECONDS", 60))
        while True:
            main([argv[0], "all"])
            time.sleep(seconds)
    if cmd == "backtest":
        run_backtest()
        return 0
    if cmd not in ("all", "memes", "coinbase", "report"):
        log(__doc__)
        return 2
    news, failures, ran = [], 0, 0
    for bot, fn in (("memes", run_memes), ("coinbase", run_coinbase)):
        if cmd not in (bot, "all"):
            continue
        ran += 1
        try:
            news += fn()
            save_status(bot)
        except Exception as e:
            failures += 1
            log(f"[{bot}] failed:\n" + traceback.format_exc())
            save_status(bot, f"{type(e).__name__}: {e}")
    if cmd == "all":
        today = utcnow().date().isoformat()
        if not BACKTEST.exists() or f"Run on: {today}" not in BACKTEST.read_text():
            try:
                run_backtest()       # refresh once a day
            except Exception as e:
                log(f"[backtest] skipped: {e}")
    report = build_report()
    if cmd == "report":
        log(report)
    if news:
        notify("Paper bot:\n" + "\n".join(news))
    return 1 if ran and failures == ran else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))