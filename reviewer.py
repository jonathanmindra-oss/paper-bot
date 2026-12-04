#!/usr/bin/env python3
"""Daily review: one Telegram message a day about every paper bot. Fake money only.

The workflow runs this every 5 minutes; it only sends on the first run at or after
SEND_HOUR_PT (Pacific time) each day, remembered in data_reviewer/state.json.

The message covers, per bot: balance vs start, win rate, the top 3 skip reasons in
the last 24 hours, the top 3 skeptic blocks (or would-blocks, in watch mode) in
the last 24 hours, and whether those coins would have won or lost 1h / 6h later,
plus how often they hit -40% before +3% (see skeptic.py). The spot (Coinbase) bot
gets balance vs buy-and-hold; skips/skeptic are n/a for it.

  python3 reviewer.py             send if it's due (needs TELEGRAM_BOT_TOKEN + TELEGRAM_CHAT_ID)
  python3 reviewer.py --dry-run   print today's message; send nothing, change nothing

Missing Telegram secrets skip quietly. A failed send logs only "telegram failed"
and is retried on the next run. Secrets are never printed or saved. Read-only
except data_reviewer/state.json. Standard library only.
"""

import csv
import json
import os
import re
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen

SEND_HOUR_PT = 8                 # send on the first run at or after 8:00 AM Pacific
MAX_CHARS = 4000                 # Telegram's limit is 4096
TOP_N = 3

ROOT = Path(os.environ.get("REVIEWER_ROOT") or Path(__file__).resolve().parent)
STATE = ROOT / "data_reviewer" / "state.json"
CHECKS = ROOT / "data_skeptic" / "checks.csv"
USER_AGENT = "paperbot-reviewer/1.0 (paper trading)"

# (name, skeptic bot name, trades csv, signals csv, kind, starting balance)
MEME_BOTS = [
    ("Main meme bot", "main", "data/meme_trades.csv", "data/meme_signals.csv", "meme", 100.0),
    ("Quick bot", "quick", "data_early/meme_trades.csv", "data_early/meme_signals.csv", "meme", 100.0),
    ("Doubler", "doubler", "data_doubler/trades.csv", "data_doubler/signals.csv", "doubler", 100.0),
]

try:
    from zoneinfo import ZoneInfo
    PT = ZoneInfo("America/Los_Angeles")
except Exception:          # no tz database: fall back to standard time
    PT = timezone(timedelta(hours=-8), "PT")


def log(msg):
    print(f"[reviewer] {msg}", flush=True)


def utcnow():
    fixed = os.environ.get("REVIEWER_NOW")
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


def num(x, default=None):
    try:
        if x is None or x == "":
            return default
        return float(x)
    except (TypeError, ValueError):
        return default


def read_csv(rel):
    path = ROOT / rel if not Path(rel).is_absolute() else Path(rel)
    try:
        with open(path, newline="", encoding="utf-8") as f:
            return list(csv.DictReader(f))
    except FileNotFoundError:
        return []


def pt_label(dt):
    d = dt.astimezone(PT)
    return d.strftime("%a %b %-d, %-I:%M %p PT")


def notify(text):
    """Send one Telegram message. Returns True only if Telegram accepted it."""
    token = os.environ.get("TELEGRAM_BOT_TOKEN")
    chat = os.environ.get("TELEGRAM_CHAT_ID")
    if not token or not chat or not text:
        return False
    try:
        body = urlencode({"chat_id": chat, "text": text[:MAX_CHARS]}).encode()
        req = Request(f"https://api.telegram.org/bot{token}/sendMessage", data=body,
                      headers={"User-Agent": USER_AGENT})
        with urlopen(req, timeout=10) as resp:
            return bool(json.loads(resp.read().decode("utf-8")).get("ok"))
    except Exception:
        log("telegram failed")
        return False


# --------------------------------------------------------------------------
# Numbers
# --------------------------------------------------------------------------

def normalize_reason(text):
    """'only 1 top traders still holding' and 'only 0 ...' -> 'only N top traders still holding'."""
    t = str(text or "").strip()
    if t.startswith("skip: "):
        t = t[6:]
    t = re.sub(r"^big-name copycat \(.*\)$", "big-name copycat", t)
    t = re.sub(r"\$[\d,]+(?:\.\d+)?", "$N", t)
    t = re.sub(r"\d+(?:\.\d+)?%", "N%", t)
    t = re.sub(r"\d+(?:\.\d+)?", "N", t)
    t = re.sub(r"\(tracker only logs this from Solana Tracker\)", "", t).strip()
    return t


def balance(trades, start):
    done = [t for t in trades if t.get("status") == "closed"]
    open_t = [t for t in trades if t.get("status") == "open"]
    pnl = sum(num(t.get("pnl"), 0.0) for t in done)
    cash = start + pnl - sum(num(t.get("usd_in"), 0.0) for t in open_t)
    value = cash + sum(num(t.get("tokens"), 0.0) * num(t.get("last_price"), 0.0) for t in open_t)
    wins = sum(num(t.get("pnl"), 0.0) > 0 for t in done)
    return value, len(done), wins, len(open_t)


def top_skips(signals, kind, since):
    counts = {}
    for s in signals:
        if kind == "meme":
            t, decision = parse_time(s.get("seen_utc")), s.get("decision") or ""
            if not decision.startswith("skip: "):
                continue
            reason = decision[6:]
        else:
            t, reason = parse_time(s.get("time_utc")), s.get("reason") or ""
            if (s.get("decision") or "") != "skip":
                continue
        if t is None or t < since or reason.startswith("skeptic:"):
            continue          # skeptic blocks are listed on their own line
        key = normalize_reason(reason)
        counts[key] = counts.get(key, 0) + 1
    return sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))[:TOP_N], sum(counts.values())


RULE_NAMES = {"bundlers": "bundlers over 5%", "botted": "botted buying",
              "uniform": "uniform buy sizes", "dev_rugs": "dev rugged before",
              "no_data": "no data (fail closed)",
              "one_candle": "one-candle launch",
              "copycat_launch": "copycat launch",
              # BLOCK_NOW rules: block the doubler, watch-only for main/quick
              "few_holders": "few holders",
              "dev_holds": "dev holds over 15%"}


FLAGGED = ("block", "would_block")


def skeptic_summary(checks, bot, since):
    rows = [r for r in checks if r.get("bot") == bot and (parse_time(r.get("time_utc")) or since) >= since]
    blocks = [r for r in rows if r.get("decision") in FLAGGED]
    watch = sum(r.get("decision") == "would_block" for r in blocks)
    rules = {}
    for r in blocks:
        for rule in filter(None, (r.get("rules") or "").split(";")):
            name = RULE_NAMES.get(rule, rule)
            rules[name] = rules.get(name, 0) + 1
    no_data = sum(r.get("decision") == "allow-no-data" for r in rows)
    return dict(checks=len(rows), blocks=len(blocks), watch=watch, no_data=no_data,
                top=sorted(rules.items(), key=lambda kv: (-kv[1], kv[0]))[:TOP_N])


def tally(rows):
    """'1h won 2 / lost 3, 6h won 1 / lost 1 (2 pending)'."""
    parts, pending = [], 0
    for lab in ("1h", "6h"):
        won = sum(r.get(f"result_{lab}") == "won" for r in rows)
        lost = sum(r.get(f"result_{lab}") == "lost" for r in rows)
        pending = max(pending, sum(r.get(f"price_{lab}") in (None, "") for r in rows))
        parts.append(f"{lab} won {won} / lost {lost}")
    return ", ".join(parts) + (f" ({pending} pending)" if pending else "")


def path_tally(rows):
    """'hit -40% first 2 / +3% first or never -40% 3 (1 pending)'."""
    yes = sum(r.get("hit_stop40_first") == "yes" for r in rows)
    no = sum(r.get("hit_stop40_first") == "no" for r in rows)
    pending = sum(r.get("hit_stop40_first") in (None, "") for r in rows)
    text = f"hit -40% first {yes} / +3% first or never -40% {no}"
    if pending:
        text += f" ({pending} pending)"
    return text


def skipped_tracker_fail_lines(checks):
    """How doubler coins skipped for 'tracker fail' would have done (shadow rows in
    checks.csv, decision=skip_tracker_fail, filled by the Skeptic outcomes step)."""
    rows = [r for r in checks if r.get("decision") == "skip_tracker_fail"]
    if not rows:
        return []
    n = len(rows)
    plus3 = sum(num(r.get("max_chg_6h"), -1) >= 0.03 for r in rows)
    plus3_first = sum(r.get("hit_stop40_first") == "no" for r in rows)
    stop_first = sum(r.get("hit_stop40_first") == "yes" for r in rows)
    pending = n - plus3_first - stop_first
    doubled = sum((num(r.get("max_chg_6h")) or -1) >= 1.0 for r in rows)
    out = [f"  Doubler skipped (tracker fail), shadow-tracked (all time): {n}",
           f"    reached +3% within 6h: {plus3}",
           f"    +3% first or never -40%: {plus3_first} / -40% first: {stop_first}"
           + (f" / pending: {pending}" if pending else ""),
           f"    reached +100% (doubler take profit) within 6h: {doubled}"]
    out.append(f"    snapshots: {tally(rows)}")
    return out


def doubler_tracker_filter_lines(trades):
    """How doubler buys the tracker marked pass / fail did (count, wins, P&L).

    Uses the tracker_filter column logged on the trade; older trades without it fall
    back to the tracker's coins.csv row for the same mint (one row per mint).
    """
    logged = {(r.get("mint") or ""): r for r in read_csv("data_tracker/coins.csv")}
    groups = {"pass": [], "fail": [], "unknown": []}
    for t in trades:
        f = (t.get("tracker_filter") or "").strip().lower()
        if not f:
            f = ((logged.get(t.get("mint")) or {}).get("filter") or "").strip().lower()
        groups[f if f in ("pass", "fail") else "unknown"].append(t)
    out = []
    for key in ("pass", "fail", "unknown"):
        g = groups[key]
        if not g and key == "unknown":
            continue
        done = [t for t in g if t.get("status") == "closed"]
        wins = sum(num(t.get("pnl"), 0.0) > 0 for t in done)
        pnl = sum(num(t.get("pnl"), 0.0) for t in done)
        n_open = len(g) - len(done)
        label = {"pass": "tracker pass", "fail": "tracker fail", "unknown": "tracker filter unknown"}[key]
        out.append(f"    {label}: {len(g)} buys, {wins}/{len(done)} wins, P&L {'+' if pnl >= 0 else '-'}${abs(pnl):.2f}"
                   + (f", {n_open} open" if n_open else ""))
    return ["  Doubler buys by tracker filter (all time):"] + out if out else []


def spot_line():
    eq = read_csv("data/coinbase_equity.csv")
    trades = read_csv("data/coinbase_trades.csv")
    if not eq:
        return "Spot bot (BTC/ETH/SOL): no data yet"
    last = eq[-1]
    value, bh = num(last.get("equity"), 0.0), num(last.get("buy_and_hold"), 0.0)
    start = 50.0
    try:
        start = float(json.loads((ROOT / "data/coinbase_state.json").read_text()).get("start_bankroll", 50.0))
    except Exception:
        pass
    return (f"Spot bot (BTC/ETH/SOL): ${value:.2f} (started ${start:.2f}) vs buy-and-hold ${bh:.2f} "
            f"at the last daily check; {len(trades)} trades. Skips/skeptic: n/a")


def build_message(now):
    since = now - timedelta(hours=24)
    checks = read_csv(CHECKS)
    lines = [f"Paper bots daily review, {pt_label(now)} (fake money only)", ""]
    for name, bot, trades_csv, signals_csv, kind, start in MEME_BOTS:
        try:
            value, closed, wins, n_open = balance(read_csv(trades_csv), start)
            rate = f"{wins}/{closed} ({wins / closed:.0%})" if closed else "n/a (no closed trades)"
            lines.append(f"{name}: ${value:.2f} (started ${start:.2f}, {value / start - 1:+.0%})")
            lines.append(f"  Win rate: {rate}; open {n_open}")
            skips, n_skips = top_skips(read_csv(signals_csv), kind, since)
            if skips:
                lines.append(f"  Top skips 24h ({n_skips} total): "
                             + "; ".join(f"{k} {v}" for k, v in skips))
            else:
                lines.append("  Top skips 24h: none")
            sk = skeptic_summary(checks, bot, since)
            if sk["checks"]:
                top = "; ".join(f"{k} {v}" for k, v in sk["top"]) or "none"
                # Prefer "would block" when this bot's flagged checks were in watch mode.
                verb = "would block" if sk["watch"] == sk["blocks"] and sk["blocks"] else (
                    "would block / blocked" if sk["watch"] else "blocked")
                lines.append(f"  Skeptic 24h: {sk['checks']} check{'' if sk['checks'] == 1 else 's'}, "
                             f"{sk['blocks']} {verb}"
                             + (f", {sk['no_data']} no data (allowed)" if sk["no_data"] else "")
                             + f". Top {verb}: {top}")
                blocked = [r for r in checks if r.get("bot") == bot and r.get("decision") in FLAGGED
                           and (parse_time(r.get("time_utc")) or since) >= now - timedelta(hours=48)]
                if blocked:
                    label = "Would-block" if all(r.get("decision") == "would_block" for r in blocked) else "Flagged"
                    lines.append(f"  {label} coins (48h) would have: {tally(blocked)}")
                    lines.append(f"  6h path: {path_tally(blocked)}")
            else:
                lines.append("  Skeptic 24h: no buys reached it")
            if bot == "doubler":
                lines.extend(doubler_tracker_filter_lines(read_csv(trades_csv)))
                lines.extend(skipped_tracker_fail_lines(checks))
        except Exception as e:
            lines.append(f"{name}: couldn't read its data ({type(e).__name__})")
        lines.append("")
    try:
        lines.append(spot_line())
    except Exception as e:
        lines.append(f"Spot bot: couldn't read its data ({type(e).__name__})")

    # Overall skeptic scorecard: flagged (would_block or block) vs clean allows, all time.
    flagged = [r for r in checks if r.get("decision") in FLAGGED]
    would = [r for r in flagged if r.get("decision") == "would_block"]
    blocked = [r for r in flagged if r.get("decision") == "block"]
    allowed = [r for r in checks if r.get("decision", "").startswith("allow")]
    if checks:
        lines.append("")
        parts = []
        if would:
            parts.append(f"would block {len(would)}")
        if blocked:
            parts.append(f"blocked {len(blocked)}")
        lines.append(f"Skeptic all time: {', '.join(parts) or 'no flags'} -> {tally(flagged)}")
        if flagged:
            lines.append(f"  6h path: {path_tally(flagged)}")
        lines.append(f"  allowed {len(allowed)} -> {tally(allowed)}")
        lines.append("  (won = price more than 3% higher than at the check; "
                     "hit -40% first = saw -40% before ever seeing +3%)")
    try:
        n = sum((parse_time(r.get("time_utc")) or since) >= since for r in read_csv("data_tracker/coins.csv"))
        lines.append(f"Tracker (tracking only): {n} new coins logged in 24h")
    except Exception:
        pass
    text = "\n".join(lines).strip()
    if len(text) > MAX_CHARS:
        text = text[:MAX_CHARS - 20] + "\n...(cut short)"
    return text


def main(argv):
    try:
        now = utcnow()
        if "--dry-run" in argv:
            print(build_message(now))
            return 0
        local = now.astimezone(PT)
        today = local.date().isoformat()
        try:
            state = json.loads(STATE.read_text())
            if not isinstance(state, dict):
                state = {}
        except Exception:
            state = {}
        if state.get("last_sent_date") == today:
            log(f"already sent today ({today} PT)")
            return 0
        if local.hour < SEND_HOUR_PT:
            log(f"not time yet (sends at {SEND_HOUR_PT}:00 AM PT)")
            return 0
        if not os.environ.get("TELEGRAM_BOT_TOKEN") or not os.environ.get("TELEGRAM_CHAT_ID"):
            log("Telegram not set up; skipping")
            return 0
        if notify(build_message(now)):
            state.update(last_sent_date=today, last_sent_utc=now.strftime("%Y-%m-%dT%H:%M:%SZ"))
            STATE.parent.mkdir(parents=True, exist_ok=True)
            STATE.write_text(json.dumps(state, indent=1))
            log(f"daily review sent ({today} PT)")
        return 0
    except Exception as e:
        log(f"failed ({type(e).__name__})")
        return 0      # never fail the workflow over a report


if __name__ == "__main__":
    sys.exit(main(sys.argv))
