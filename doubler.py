#!/usr/bin/env python3
"""Doubler paper bot: fake money only. Never real trades.

Every run (the workflow calls it after the tracker):
  1. Read coins the tracker just logged (data_tracker/coins.csv, first-sight rows).
  2. Paper-buy those that are 20 minutes old or less, have a market cap between
     $12,500 and $50,000 at buy time, and were at least 72% up the pump.fun
     bonding curve when the tracker saw them (graduated coins are skipped).
  3. Sell at +100%, at -40%, or after 1 hour. Missing prices and rugs are
     handled the same way as the meme bots in paperbot.py.
  4. Write data_doubler/ (trades, signals, state, status, REPORT.md).

It only reads data_tracker/; it never writes it, and it never touches data/,
data_early/, paperbot.py or tracker.py. Right before each paper buy it asks
skeptic.py (which logs to data_skeptic/). In watch mode a would-block still
buys; in block mode a skeptic hit is a normal skip. Lookups are optional: a
failure skips that coin or that exit check and the run keeps going. Standard
library only.
No wallet, no keys, no real orders.
"""

import csv
import json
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
# Settings (same fee and slippage as the meme bots; the rest are doubler rules)
# --------------------------------------------------------------------------

def _env(name, default, cast=float):
    """A setting from the environment; bad values keep the default."""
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


DATA = Path(os.environ.get("DOUBLER_DATA") or Path(__file__).resolve().parent / "data_doubler")
TRACKER_COINS = Path(os.environ.get("DOUBLER_TRACKER_COINS")
                     or Path(__file__).resolve().parent / "data_tracker" / "coins.csv")
DEX_API = os.environ.get("DEX_API", "https://api.dexscreener.com")
USER_AGENT = "paperbot-doubler/1.0 (paper trading; read-only public data)"

START_BANKROLL = _env("DOUBLER_START_BANKROLL", 100.0)
BET = _env("DOUBLER_BET", 0.05)                 # 5% of bankroll per coin
MAX_OPEN = int(_env("DOUBLER_MAX_OPEN", 15))
MIN_BUY = _env("DOUBLER_MIN_BUY", 2.0)
MIN_MCAP = _env("DOUBLER_MIN_MCAP", 12_500.0)
MAX_MCAP = _env("DOUBLER_MAX_MCAP", 50_000.0)
MAX_COIN_AGE_MIN = _env("DOUBLER_MAX_COIN_AGE_MIN", 20.0)
MIN_CURVE_PCT = _env("DOUBLER_MIN_CURVE_PCT", 72.0)
TAKE_PROFIT = _env("DOUBLER_TAKE_PROFIT", 1.00)  # sell at +100%
STOP_LOSS = _env("DOUBLER_STOP_LOSS", 0.40)      # sell at -40%
MAX_HOURS = _env("DOUBLER_MAX_HOURS", 1.0)       # sell after 1 hour
# Copied from paperbot.py meme settings: 0.5% fee, no flat minimum, 1% slippage.
FEE_RATE = _env("DOUBLER_FEE_RATE", 0.005)
MIN_FEE = _env("DOUBLER_MIN_FEE", 0.0)
SLIPPAGE = _env("DOUBLER_SLIPPAGE", 0.01)
RUG_LIQUIDITY = _env("DOUBLER_RUG_LIQUIDITY", 1_000.0)

TRADES = DATA / "trades.csv"
SIGNALS = DATA / "signals.csv"
STATE = DATA / "state.json"
STATUS = DATA / "status.json"
REPORT = DATA / "REPORT.md"

TRADE_FIELDS = [
    "id", "opened_utc", "symbol", "mint", "sources", "age_min", "curve_pct",
    "mcap_at_log", "mcap_at_buy", "entry_price", "usd_in", "fee_in", "tokens",
    "liquidity", "status", "last_price", "last_price_utc", "best_gain", "low_liq_utc",
    "exit_reason", "closed_utc", "exit_price", "usd_out", "fee_out", "pnl", "hours_held",
    # Tracker's pass/fail for the coin when the doubler bought it (added at the end)
    "tracker_filter", "tracker_filter_reason",
]
SIGNAL_FIELDS = [
    "time_utc", "first_seen_utc", "symbol", "mint", "sources", "age_min",
    "curve_pct", "mcap_usd", "graduated", "price", "liquidity", "decision", "reason",
]
DEX_LINK = "https://dexscreener.com/solana/{mint}"
FOMO_LINK = "https://fomo.family/tokens/solana/{mint}"


# --------------------------------------------------------------------------
# Helpers
# --------------------------------------------------------------------------

def log(msg):
    print(f"[doubler] {msg}", flush=True)


def notify(text):
    """Send a Telegram message if TELEGRAM_BOT_TOKEN and TELEGRAM_CHAT_ID are set.

    Missing secrets skip quietly. Failures are caught and never raised.
    The token is never printed or logged.
    """
    token = os.environ.get("TELEGRAM_BOT_TOKEN")
    chat = os.environ.get("TELEGRAM_CHAT_ID")
    if not token or not chat or not text:
        return
    try:
        body = urlencode({"chat_id": chat, "text": text[:3900]}).encode()
        req = Request(f"https://api.telegram.org/bot{token}/sendMessage", data=body,
                      headers={"User-Agent": USER_AGENT})
        urlopen(req, timeout=10).read()
    except Exception:
        log("telegram failed")


def buy_amount(bankroll, cash):
    """USD to put in: BET of bankroll, floored at MIN_BUY when cash allows."""
    usd = min(bankroll * BET, cash)
    if usd < MIN_BUY <= cash:
        return MIN_BUY
    return usd


def skeptic_gate(mint, symbol, q):
    """Last check before a paper buy (skeptic.py). None = buy; else a skip reason.

    Never raises: if skeptic.py is missing or errors, the buy goes ahead and the
    problem is logged (skeptic fails open by default).
    """
    try:
        import skeptic
        allowed, reasons, _ = skeptic.check("doubler", mint, {
            "symbol": symbol, "price": (q or {}).get("price"), "mcap": (q or {}).get("mcap")})
    except Exception as e:
        log(f"skeptic: no data (skeptic unavailable: {type(e).__name__}); buy allowed")
        return None
    if allowed:
        return None
    return "skeptic: " + "; ".join(reasons or ["blocked"])


def sell_result(reason):
    """Map an exit reason to take profit / stop loss / rugged / time limit."""
    key = (reason or "").split(" (")[0].strip().lower()
    if key in ("take profit", "stop loss", "rugged", "time limit"):
        return key
    return key or "sold"


def buy_alert_text(symbol, mcap, price, curve, mint):
    mcap_s = f"${mcap:,.0f}" if mcap is not None else "unknown"
    if price is None:
        price_s = "unknown"
    else:
        price_s = f"${price:.8g}"
    curve_s = f"{curve}%" if curve not in (None, "") else "unknown"
    mint = mint or ""
    return "\n".join([
        f"Doubler PAPER BUY {symbol}",
        f"Market cap: {mcap_s}",
        f"Price: {price_s}",
        f"Curve: {curve_s}",
        f"Mint: {mint}",
        f"FOMO: {FOMO_LINK.format(mint=mint)}",
        f"DEX: {DEX_LINK.format(mint=mint)}",
    ])


def sell_alert_text(symbol, reason, usd_in, pnl):
    result = sell_result(reason)
    if usd_in:
        pct = f"{pnl / usd_in:+.0%}"
    else:
        pct = "n/a"
    return "\n".join([
        f"Doubler PAPER SELL {symbol}",
        result,
        f"P&L: {pct}",
    ])


def utcnow():
    fixed = os.environ.get("DOUBLER_NOW")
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


def fnum(x, default=0.0):
    try:
        if x is None or x == "":
            return default
        return float(x)
    except (TypeError, ValueError):
        return default


def fnum_or_none(x):
    try:
        if x is None or x == "":
            return None
        return float(x)
    except (TypeError, ValueError):
        return None


def money(x):
    return f"{'-' if x < 0 else '+'}${abs(x):.2f}"


def fee_on(usd):
    return max(usd * FEE_RATE, MIN_FEE) if usd > 0 else 0.0


def get_json(url, params=None, tries=4):
    """GET a URL and parse JSON, retrying on rate limits and server errors."""
    if params:
        url = url + "?" + urlencode(params, doseq=True)
    delay = 2.0
    for attempt in range(tries):
        try:
            h = {"User-Agent": USER_AGENT, "Accept": "application/json"}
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


def load_state():
    if not STATE.exists():
        return {"cursor": "", "seen": []}
    try:
        st = json.loads(STATE.read_text())
        if not isinstance(st, dict):
            return {"cursor": "", "seen": []}
        st.setdefault("cursor", "")
        st.setdefault("seen", [])
        if not isinstance(st["seen"], list):
            st["seen"] = []
        return st
    except (ValueError, OSError) as e:
        log(f"state.json unreadable ({e}); starting fresh")
        return {"cursor": "", "seen": []}


def save_state(state):
    DATA.mkdir(parents=True, exist_ok=True)
    tmp = STATE.with_suffix(STATE.suffix + ".tmp")
    tmp.write_text(json.dumps(state, indent=1))
    tmp.replace(STATE)


def save_status(error=None):
    st = {}
    if STATUS.exists():
        try:
            st = json.loads(STATUS.read_text())
        except ValueError:
            st = {}
    entry = st.setdefault("doubler", {})
    if error:
        entry.update(ok=False, last_error=error[:300], last_error_utc=iso(utcnow()))
    else:
        entry.update(ok=True, last_ok_utc=iso(utcnow()))
    DATA.mkdir(parents=True, exist_ok=True)
    STATUS.write_text(json.dumps(st, indent=1))


def dex_prices(mints):
    """Best-liquidity DEX Screener quote per Solana mint.

    Same shape as paperbot.dex_prices: (quotes, checked), where quotes maps
    mint -> dict(price, liq, mcap, created, name, symbol) and checked is every
    mint DEX Screener answered for (a checked mint with no quote has no pool).
    A failed lookup leaves that chunk out of checked so a later run can retry.
    """
    quotes, checked = {}, set()
    mints = sorted({m for m in mints if m})
    for i in range(0, len(mints), 30):
        chunk = mints[i:i + 30]
        try:
            pairs = get_json(f"{DEX_API}/tokens/v1/solana/{quote(','.join(chunk), safe=',')}")
        except Exception as e:
            log(f"DEX Screener lookup failed ({e})")
            continue
        checked.update(chunk)
        if isinstance(pairs, dict):
            pairs = pairs.get("pairs") or []
        for p in pairs or []:
            mint = (p.get("baseToken") or {}).get("address")
            price = fnum_or_none(p.get("priceUsd"))
            if mint not in chunk or not price:
                continue
            liq = fnum((p.get("liquidity") or {}).get("usd"), 0.0)
            mcap = fnum(p.get("marketCap"), 0.0) or fnum(p.get("fdv"), 0.0)
            created = fnum(p.get("pairCreatedAt"), 0.0)
            if created:
                old = (quotes.get(mint) or {}).get("created") or created
                created = min(created, old)
            if mint not in quotes or liq > quotes[mint]["liq"]:
                base = p.get("baseToken") or {}
                quotes[mint] = dict(price=price, liq=liq, mcap=mcap, created=created,
                                    name=str(base.get("name") or ""),
                                    symbol=str(base.get("symbol") or ""),
                                    dex_id=str(p.get("dexId") or ""))
            elif created:
                quotes[mint]["created"] = min(created, quotes[mint].get("created") or created)
    return quotes, checked


def coin_age_min(row, quote, now):
    """Age in minutes at `now`. Prefer DEX Screener pairCreatedAt; else tracker age."""
    if quote and quote.get("created"):
        return max(0.0, (now.timestamp() * 1000 - quote["created"]) / 60000)
    seen = parse_time(row.get("time_utc"))
    logged = fnum_or_none(row.get("age_min"))
    if seen is not None and logged is not None:
        return max(0.0, logged + (now - seen).total_seconds() / 60)
    if logged is not None:
        return max(0.0, logged)
    return None


def close_trade(t, price, reason, now):
    fill = price * (1 - SLIPPAGE)
    gross = fnum(t["tokens"]) * fill
    fee = min(fee_on(gross), gross)
    usd_out = gross - fee
    pnl = usd_out - fnum(t["usd_in"])
    hours = (now - parse_time(t["opened_utc"])).total_seconds() / 3600
    t.update(status="closed", exit_reason=reason, closed_utc=iso(now),
             exit_price=f"{price:.10g}", usd_out=f"{usd_out:.2f}", fee_out=f"{fee:.2f}",
             pnl=f"{pnl:.2f}", hours_held=f"{hours:.1f}")
    notify(sell_alert_text(t["symbol"], reason, fnum(t["usd_in"]), pnl))
    return f"PAPER SELL {t['symbol']}: {reason}, P&L {pnl:+.2f}"


# --------------------------------------------------------------------------
# Report
# --------------------------------------------------------------------------

def build_report(trades, now=None):
    now = now or utcnow()
    lines = ["# Doubler paper bot\n",
             f"Updated {now.strftime('%Y-%m-%d %H:%M')} UTC. Fake money only. "
             "Buys coins the tracker just logged that are 20 min old or less, "
             f"market cap ${MIN_MCAP:,.0f}–${MAX_MCAP:,.0f}, bonding curve "
             f"{MIN_CURVE_PCT:g}%+.\n"]
    try:
        status = json.loads(STATUS.read_text()) if STATUS.exists() else {}
    except ValueError:
        status = {}
    st = (status.get("doubler") or {})
    if not st.get("ok", True):
        when = st.get("last_error_utc", "?")[:16].replace("T", " ")
        good = st.get("last_ok_utc", "never")[:16].replace("T", " ")
        lines.append(f"**Problem: the doubler bot failed on its last run ({when} UTC): "
                     f"{st.get('last_error', '?')}. Last good run: {good}.**\n")

    done = [t for t in trades if t.get("status") == "closed"]
    open_t = [t for t in trades if t.get("status") == "open"]
    pnl = sum(fnum(t["pnl"]) for t in done)
    wins = [t for t in done if fnum(t["pnl"]) > 0]
    losses = [t for t in done if fnum(t["pnl"]) <= 0]
    cash = START_BANKROLL + pnl - sum(fnum(t["usd_in"]) for t in open_t)
    open_value = sum(fnum(t["tokens"]) * fnum(t["last_price"]) for t in open_t)
    value = cash + open_value
    win_rate = (len(wins) / len(done)) if done else None

    lines.append(f"- Account value: ${value:.2f} ({value / START_BANKROLL - 1:+.1%}) = "
                 f"cash ${cash:.2f} + open coins ${open_value:.2f} (started ${START_BANKROLL:.2f})")
    rate = f"{win_rate:.0%}" if win_rate is not None else "n/a"
    lines.append(f"- Closed trades: {len(done)} | wins {len(wins)} | win rate {rate} | open {len(open_t)}")
    if done:
        avg_win = statistics.mean([fnum(t["pnl"]) for t in wins]) if wins else 0.0
        avg_loss = statistics.mean([fnum(t["pnl"]) for t in losses]) if losses else 0.0
        lines.append(f"- Profit: {money(pnl)} | average win {money(avg_win)} | average loss {money(avg_loss)}")
        reasons = {}
        for t in done:
            key = (t.get("exit_reason") or "").split(" (")[0] or "unknown"
            reasons[key] = reasons.get(key, 0) + 1
        lines.append("- How trades ended: " + ", ".join(f"{k} {v}" for k, v in sorted(reasons.items())))

    if open_t:
        lines.append("\n| Holding | Bought (UTC) | In | Now | Link |\n|---|---|---|---|---|")
        for t in open_t:
            g = fnum(t["last_price"]) / fnum(t["entry_price"], 1) - 1 if t.get("last_price") else 0
            link = DEX_LINK.format(mint=t["mint"])
            lines.append(f"| {t['symbol']} | {t['opened_utc'][5:16].replace('T', ' ')} | "
                         f"${fnum(t['usd_in']):.2f} | {g:+.0%} | [DEX]({link}) |")
    if done:
        lines.append("\n| Sold (UTC) | Coin | P&L | Why | Link |\n|---|---|---|---|---|")
        for t in done[-15:]:
            link = DEX_LINK.format(mint=t["mint"])
            lines.append(f"| {t['closed_utc'][5:16].replace('T', ' ')} | {t['symbol']} | "
                         f"{money(fnum(t['pnl']))} | {t['exit_reason']} | [DEX]({link}) |")

    bet = START_BANKROLL * BET
    cost = (2 * fee_on(bet) / bet + 2 * SLIPPAGE) if bet else 0
    lines.append(f"\nFees + slippage on a ${bet:.0f} paper trade cost about {cost:.0%} round trip "
                 f"({FEE_RATE:.1%} fee and {SLIPPAGE:.0%} slippage each way), same as the meme bots.")
    text = "\n".join(lines) + "\n"
    DATA.mkdir(parents=True, exist_ok=True)
    REPORT.write_text(text)
    return text


# --------------------------------------------------------------------------
# Run
# --------------------------------------------------------------------------

def new_tracker_coins(state, now):
    """Coins the tracker first logged since the last run, each considered once.

    First run (no cursor): set the cursor to the latest coins.csv time and do
    not buy the history. Later runs take rows newer than the cursor whose mint
    is not already in the seen set. A missing or unreadable coins.csv is
    treated as no new coins.
    """
    try:
        rows = read_csv(TRACKER_COINS)
    except Exception as e:
        log(f"could not read tracker coins ({e})")
        return [], True  # bootstrap-style: don't crash; nothing new

    seen = set(state.get("seen") or [])
    if not state.get("cursor"):
        times = [parse_time(r.get("time_utc")) for r in rows]
        times = [t for t in times if t]
        state["cursor"] = iso(max(times)) if times else iso(now)
        state["seen"] = sorted(seen)
        log(f"first run: cursor {state['cursor']} "
            f"({len(rows)} existing tracker coins, no backfill)")
        return [], True

    cursor_t = parse_time(state.get("cursor"))
    fresh = []
    for r in rows:
        mint = r.get("mint")
        if not mint or mint in seen:
            continue
        t = parse_time(r.get("time_utc"))
        if cursor_t and t and t <= cursor_t:
            continue
        if cursor_t and not t:
            continue  # no timestamp: don't treat historical blanks as new
        fresh.append(r)
    return fresh, False


def maybe_close(t, quotes, checked, now, news):
    """Exit rules copied from paperbot.run_memes, with this bot's 1-hour limit."""
    q = quotes.get(t["mint"])
    hours = (now - parse_time(t["opened_utc"])).total_seconds() / 3600
    # DEX Screener reports no liquidity for pump.fun bonding-curve pairs, so
    # liq is 0 there even when the coin trades fine. Only use the liquidity
    # rug check on real pools; curve coins exit via stop/take profit/time.
    if q and q["liq"] < RUG_LIQUIDITY and q.get("dex_id") != "pumpfun":
        # liquidity gone. Wait one more check 10+ min later: a pump.fun coin
        # moving to its new pool can look like this for a minute.
        if not t.get("low_liq_utc"):
            t["low_liq_utc"] = iso(now)
        elif now - parse_time(t["low_liq_utc"]) >= timedelta(minutes=10):
            news.append(close_trade(t, 0.0, "rugged (liquidity gone)", now))
    elif q:
        t["low_liq_utc"] = ""
        gain = q["price"] / fnum(t["entry_price"]) - 1
        t.update(last_price=f"{q['price']:.10g}", last_price_utc=iso(now),
                 best_gain=f"{max(fnum(t['best_gain'], -1.0), gain):.4f}")
        if gain >= TAKE_PROFIT:
            news.append(close_trade(t, q["price"], f"take profit ({gain:+.0%})", now))
        elif gain <= -STOP_LOSS:
            news.append(close_trade(t, q["price"], f"stop loss ({gain:+.0%})", now))
        elif hours >= MAX_HOURS:
            news.append(close_trade(t, q["price"], f"time limit ({gain:+.0%})", now))
    else:
        last = parse_time(t.get("last_price_utc") or t["opened_utc"])
        if t["mint"] in checked and last and now - last > timedelta(hours=6):
            news.append(close_trade(t, 0.0, "rugged (no pool for 6h)", now))
        elif hours >= MAX_HOURS + 6 and t.get("last_price"):
            news.append(close_trade(t, fnum(t["last_price"]), "time limit (stale price)", now))


def decide_buy(row, quote, now, holding, n_open, bankroll, cash):
    """Return (reason, age) — reason is None if the coin should be bought."""
    mint = row.get("mint")
    curve = fnum_or_none(row.get("curve_pct"))
    graduated = (row.get("graduated") or "").strip().lower()
    age = coin_age_min(row, quote, now)
    if graduated == "yes":
        return "already graduated", age
    if curve is None:
        return "no bonding-curve % (tracker only logs this from Solana Tracker)", age
    if curve < MIN_CURVE_PCT:
        return f"bonding curve only {curve:g}%", age
    if age is None:
        return "coin launch time unknown", age
    if age > MAX_COIN_AGE_MIN:
        return f"coin is {age:.0f} min old", age
    if not quote:
        return "no DEX Screener price yet", age
    mcap = quote["mcap"]
    if not (MIN_MCAP <= mcap <= MAX_MCAP):
        return f"market cap ${mcap:,.0f} outside range", age
    if mint in holding:
        return "already holding it", age
    if n_open >= MAX_OPEN:
        return f"already holding {MAX_OPEN} coins", age
    if cash < MIN_BUY:
        return f"bet ${min(bankroll * BET, cash):.2f} is under the ${MIN_BUY:g} minimum buy", age
    return None, age


def trade_fields():
    """TRADE_FIELDS, with any extra columns already in trades.csv kept at the end."""
    header = []
    if TRADES.exists():
        try:
            with open(TRADES, newline="", encoding="utf-8") as f:
                header = next(csv.reader(f), [])
        except Exception:
            header = []
    return TRADE_FIELDS + [h for h in header if h and h not in TRADE_FIELDS]


def tracker_rows_by_mint():
    """{mint: tracker coins.csv row} (read only). Empty if unreadable."""
    try:
        return {r["mint"]: r for r in read_csv(TRACKER_COINS) if r.get("mint")}
    except Exception:
        return {}


def shadow_tracker_fail(mint, symbol, q, tfilter, freason):
    """Log a tracker-fail skip to data_skeptic/checks.csv (decision=skip_tracker_fail) so
    the Skeptic outcomes step tracks what the coin did. Free tracker data only: no
    Solana Tracker calls. Never raises and never affects the skip."""
    try:
        import skeptic
        skeptic.shadow_tracker_fail("doubler", mint, {
            "symbol": symbol, "price": (q or {}).get("price"), "mcap": (q or {}).get("mcap"),
            "tracker_filter": tfilter, "tracker_filter_reason": freason})
    except Exception as e:
        log(f"shadow log unavailable ({type(e).__name__})")


def holder_data_available(mint, row):
    """Is there tracker holder/dev data for this coin (holders or dev_pct logged)?

    The doubler only ever sees coins from the tracker's coins.csv, and the tracker
    runs before the doubler in the workflow, so `row` itself is normally that row.
    Falls back to skeptic's lookup (rows logged before now). Unreadable -> no data,
    so the doubler waits (fail closed, as asked) instead of buying blind.
    """
    if row is not None and (fnum_or_none(row.get("holders")) is not None
                            or fnum_or_none(row.get("dev_pct")) is not None):
        return True
    try:
        import skeptic
        return bool(skeptic.holder_dev_data_available(mint))
    except Exception:
        return False


def run():
    now = utcnow()
    DATA.mkdir(parents=True, exist_ok=True)
    trades = read_csv(TRADES)
    signals = read_csv(SIGNALS)
    state = load_state()
    news = []

    fresh, bootstrapped = new_tracker_coins(state, now)
    seen = set(state.get("seen") or [])

    # Coins skipped last run(s) with "waiting for holder data": they are behind the
    # cursor, so add them back here until they get data or an existing rule skips them.
    waiting = [m for m in (state.get("waiting_holder_data") or []) if m and m not in seen]
    if waiting and not bootstrapped:
        have = {r.get("mint") for r in fresh}
        trows = tracker_rows_by_mint()
        for m in waiting:
            if m not in have and m in trows:
                fresh.append(trows[m])
    still_waiting = []

    # Pre-filter obvious skips before spending DEX lookups, but still mark them seen.
    to_quote = []
    pre_skips = []
    for r in fresh:
        mint = r.get("mint")
        curve = fnum_or_none(r.get("curve_pct"))
        graduated = (r.get("graduated") or "").strip().lower()
        seen_at = parse_time(r.get("time_utc"))
        logged_age = fnum_or_none(r.get("age_min"))
        age_floor = None
        if seen_at is not None and logged_age is not None:
            age_floor = logged_age + (now - seen_at).total_seconds() / 60
        elif logged_age is not None:
            age_floor = logged_age
        if graduated == "yes":
            pre_skips.append((r, "already graduated", age_floor))
        elif curve is None:
            pre_skips.append((r, "no bonding-curve % (tracker only logs this from Solana Tracker)", age_floor))
        elif curve < MIN_CURVE_PCT:
            pre_skips.append((r, f"bonding curve only {curve:g}%", age_floor))
        elif age_floor is not None and age_floor > MAX_COIN_AGE_MIN:
            pre_skips.append((r, f"coin is {age_floor:.0f} min old", age_floor))
        else:
            to_quote.append(r)

    open_t = [t for t in trades if t.get("status") == "open"]
    quotes, checked = {}, set()
    need = [t["mint"] for t in open_t] + [r["mint"] for r in to_quote]
    if need:
        try:
            quotes, checked = dex_prices(need)
        except Exception as e:
            log(f"DEX Screener batch failed ({e})")
            quotes, checked = {}, set()

    for t in open_t:
        try:
            maybe_close(t, quotes, checked, now, news)
        except Exception as e:
            log(f"exit check skipped for {t.get('symbol') or t.get('mint')} ({e})")

    realized = sum(fnum(t["pnl"]) for t in trades if t.get("status") == "closed")
    bankroll = START_BANKROLL + realized
    holding = {t["mint"] for t in trades if t.get("status") == "open"}
    cash = bankroll - sum(fnum(t["usd_in"]) for t in trades if t.get("status") == "open")
    n_bought = 0

    def log_signal(row, decision, reason, age, q):
        signals.append(dict(
            time_utc=iso(now), first_seen_utc=row.get("time_utc") or "",
            symbol=row.get("symbol") or (row.get("mint") or "")[:6],
            mint=row.get("mint") or "", sources=row.get("sources") or "",
            age_min=f"{age:.4g}" if age is not None else (row.get("age_min") or ""),
            curve_pct=row.get("curve_pct") or "",
            mcap_usd=f"{q['mcap']:.0f}" if q and q.get("mcap") else (row.get("mcap_usd") or ""),
            graduated=row.get("graduated") or "",
            price=f"{q['price']:.10g}" if q else "",
            liquidity=f"{q['liq']:.0f}" if q else "",
            decision=decision, reason=reason or "",
        ))

    for row, reason, age in pre_skips:
        log_signal(row, "skip", reason, age, None)
        if row.get("mint"):
            seen.add(row["mint"])

    for row in sorted(to_quote, key=lambda r: r.get("time_utc") or ""):
        mint = row.get("mint")
        q = quotes.get(mint)
        try:
            reason, age = decide_buy(row, q, now, holding, len(holding), bankroll, cash)
        except Exception as e:
            log(f"buy check skipped for {mint} ({e})")
            # Don't mark seen: a later run can retry this coin.
            if mint in waiting and mint not in still_waiting:
                still_waiting.append(mint)   # keep a waiting coin queued
            continue
        sym = (q or {}).get("symbol") or row.get("symbol") or (mint or "")[:6]
        if reason is None and not holder_data_available(mint, row):
            # Fail closed for the doubler (asked for): no tracker holder/dev data yet ->
            # skip this run, don't mark seen, retry next run. Existing rules above still
            # apply first, so a coin that is too old etc. is skipped normally.
            log_signal(row, "skip", "waiting for holder data", age, q)
            if mint not in still_waiting:
                still_waiting.append(mint)
            continue
        if reason is None:
            # Doubler buys only coins the tracker marked "pass".
            tfilter = (row.get("filter") or "").strip().lower()
            if not tfilter:
                # No tracker pass/fail yet: same wait-for-data behaviour as missing holder data.
                log_signal(row, "skip", "waiting for tracker pass/fail", age, q)
                if mint not in still_waiting:
                    still_waiting.append(mint)
                continue
            if tfilter != "pass":
                freason = (row.get("filter_reason") or "").strip()
                reason = f"tracker {tfilter}" + (f": {freason}" if freason else "")
                shadow_tracker_fail(mint, sym, q, tfilter, freason)
            else:
                reason = skeptic_gate(mint, sym, q)   # all buy rules passed; skeptic gets the last word
        if reason is None:
            usd = buy_amount(bankroll, cash)
            fee = fee_on(usd)
            entry = q["price"] * (1 + SLIPPAGE)
            trades.append(dict(
                id=f"{mint}|{iso(now)}", opened_utc=iso(now), symbol=sym, mint=mint,
                sources=row.get("sources") or "", age_min=f"{age:.4g}" if age is not None else "",
                curve_pct=row.get("curve_pct") or "",
                mcap_at_log=row.get("mcap_usd") or "",
                mcap_at_buy=f"{q['mcap']:.0f}",
                entry_price=f"{entry:.10g}", usd_in=f"{usd:.2f}", fee_in=f"{fee:.2f}",
                tokens=f"{(usd - fee) / entry:.6f}", liquidity=f"{q['liq']:.0f}",
                status="open", last_price=f"{q['price']:.10g}", last_price_utc=iso(now),
                best_gain="0", low_liq_utc="", exit_reason="", closed_utc="",
                exit_price="", usd_out="", fee_out="", pnl="", hours_held="",
                tracker_filter=(row.get("filter") or "").strip(),
                tracker_filter_reason=(row.get("filter_reason") or "").strip()))
            holding.add(mint)
            cash -= usd
            n_bought += 1
            news.append(f"PAPER BUY {sym} ${usd:.2f} @ ${q['price']:.8g} | "
                        f"mcap ${q['mcap']:,.0f} | curve {row.get('curve_pct')}% | age {age:.1f} min")
            notify(buy_alert_text(sym, q.get("mcap"), q.get("price"), row.get("curve_pct"), mint))
            log_signal(row, "BOUGHT", "", age, q)
        else:
            log_signal(row, "skip", reason, age, q)
        seen.add(mint)

    times = [parse_time(r.get("time_utc")) for r in fresh]
    times = [t for t in times if t]
    if times:
        prev = parse_time(state.get("cursor"))
        state["cursor"] = iso(max([prev] + times if prev else times))
    state["seen"] = sorted(seen)
    state["waiting_holder_data"] = [m for m in still_waiting if m not in seen]

    write_csv(TRADES, trades, trade_fields())
    write_csv(SIGNALS, signals, SIGNAL_FIELDS)
    save_state(state)
    build_report(trades, now)

    log(f"{len(fresh)} new tracker coins, {n_bought} bought, "
        f"{sum(t.get('status') == 'open' for t in trades)} open, bankroll ${bankroll:.2f}"
        + (" (bootstrap, no backfill)" if bootstrapped else ""))
    for n in news:
        log("  " + n)
    return news


def main(argv):
    try:
        news = run()
        save_status()
        if "--report" in argv:
            if REPORT.exists():
                print(REPORT.read_text(), end="")
        return 0
    except Exception as e:
        log("failed:\n" + traceback.format_exc())
        try:
            save_status(f"{type(e).__name__}: {e}")
            build_report(read_csv(TRADES))
        except Exception:
            pass
        return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
