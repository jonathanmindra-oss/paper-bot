# Crypto paper bot

Two bots trade **fake money** and log everything, so you can see whether they'd make money before you risk any.

1. **Meme coins: copy FOMO's top traders.** copy.top, a free tracker, sends an alert when 2+ top traders buy the same coin. The bot only uses Solana alerts where at least 2 of the buyers are FOMO traders. It paper-buys $5 at the live DEX Screener price, paying FOMO-style fees plus 1% slippage. It sells at +100%, at −40%, after 48 hours, or when the coin rugs. Every alert, bought or skipped, also gets its price checked 1h, 6h and 24h later, so you can see whether the signal itself is any good.
2. **Coinbase trend rules.** BTC, ETH and SOL: hold a coin while its 20-day average price is above its 50-day average, sit in cash otherwise. Scored against just buying and holding.
3. **Doubler (paper only).** After each tracker run, it looks at coins the tracker just logged. It paper-buys those that are 20 minutes old or less, have a market cap between $12,500 and $50,000, and were at least 72% of the way up the pump.fun bonding curve (the tracker stores that as `curve_pct`, from Solana Tracker). Each buy is 5% of a $100 bankroll (minimum $2), at most 15 coins at once. It sells at +100%, at −40%, or after 1 hour, with the same 0.5% fee and 1% slippage as the meme bots. Logs are in `data_doubler/`.

No wallet, no keys, no real orders.

## Setup (from your phone, about 10 minutes)

1. On github.com, create a new **public** repo (for example `paper-bot`). Public matters: GitHub Actions is free and unlimited there, so the bot can check every 5 minutes. Only paper trades go in the repo. Keys go in Secrets, which stay hidden.
2. Add the files:
   - **Add file → Upload files**: `paperbot.py` and `README.md`.
   - **Add file → Create new file**: type `.github/workflows/paperbot.yml` as the file name (the slashes make the folders), then paste in the contents of `paperbot.yml`.
3. Open the **Actions** tab. If GitHub asks, turn workflows on. Tap **paper-bot → Run workflow** for a first run.
4. Open that run's log. You want to see `[memes] ... new FOMO alerts` and `[coinbase] equity $...`. If it says `[memes] failed`, see Troubleshooting.

After that it runs itself every 5 minutes. GitHub sometimes starts scheduled runs late, or skips them at busy times.

**Private repo instead?** It works, but the free plan has about 2,000 Actions minutes a month. Change the cron line in `paperbot.yml` to `"7,37 * * * *"` (every 30 minutes, about 1,440 minutes a month). Checking every 30 minutes misses most meme entries, so public is better.

## FOMO fees

The bot uses FOMO's real numbers: about 0.5% per trade, no flat minimum fee, and a $2 minimum buy. It also adds 1% slippage each way, so a $5 paper trade costs about 3% round trip. Some coins charge more; if you notice that on the coins it's trading, raise `MEME_FEE_RATE` (see below).

## Changing settings

Any setting at the top of `paperbot.py` can be set as a repo Variable with the same name: **Settings → Secrets and variables → Actions → Variables tab → New repository variable**. Numbers like `0.95`, `$0.95` or `10%` all work. Changes apply from the next run.

| Variable | Default | What it does |
|---|---|---|
| `MEME_START_BANKROLL` | 50 | paper bankroll for memes ($) |
| `MEME_BET` | 10% | share of the bankroll per coin |
| `MEME_MAX_OPEN` | 5 | most coins held at once |
| `MEME_MIN_TOP_TRADERS` | 2 | top traders who must have bought |
| `MEME_MIN_FOMO_BUYERS` | 2 | how many buyers must be FOMO traders (pump.fun wallets don't count) |
| `MEME_TAKE_PROFIT` | 100% | sell when up this much |
| `MEME_STOP_LOSS` | 40% | sell when down this much |
| `MEME_MAX_HOURS` | 48 | sell after this many hours |
| `MEME_MIN_LIQUIDITY` | 20000 | skip coins with less liquidity ($) |
| `MEME_MIN_MCAP`, `MEME_MAX_MCAP` | 50000, 20000000 | market cap range ($) |
| `MEME_MAX_CHASE` | 50% | skip if the coin is already up this much since the alert |
| `MEME_FEE_RATE` | 0.5% | FOMO fee per trade |
| `MEME_MIN_BUY` | 2 | FOMO's minimum buy ($) |
| `MEME_SLIPPAGE` | 1% | worse price on each buy and sell |
| `CB_START_BANKROLL` | 50 | paper bankroll for Coinbase ($) |
| `CB_FEE` | 0.9% | Coinbase fee per trade |

Pick your settings early and leave them. Changing the exit rules halfway mixes two strategies in one log.

## Optional

- **copy.top key.** Without one, copy.top allows 20 calls a minute per IP address. The bot only makes a few calls per run, so you only need a key if the log shows `429` or `403` errors. Sign in at copy.top, open your account page, and create a key under "api keys" (free). Add it as a **Secret** (not a Variable) named `COPYTOP_KEY`.
- **Telegram alerts.** Secrets `TELEGRAM_BOT_TOKEN` and `TELEGRAM_CHAT_ID`, the same kind you use for Ape Radar. You get a message on every paper buy and sell.

## Reading the results

- `data/REPORT.md`: the scoreboard. It shows account value, wins, how trades ended, the alert scorecard (what alerts did 1h, 6h and 24h later, bought vs skipped), and the Coinbase bot vs buy-and-hold.
- `data/meme_signals.csv`: every FOMO alert, what the bot decided and why, and the later prices.
- `data/meme_trades.csv`: every meme paper trade.
- `data/coinbase_trades.csv`, `data/coinbase_equity.csv`, `data/BACKTEST.md`: Coinbase trades, daily value, and a replay of the last year.
- `data_doubler/REPORT.md`, `data_doubler/trades.csv`: the doubler paper bot's scoreboard (with DEX Screener links) and its trades.

## Before using real money

- **Memes**: 100+ closed paper trades, a profit after fees, and still a profit if you take out the single best trade. One lucky 10x shouldn't be the whole result. Bought alerts should also beat skipped ones in the scorecard; if they don't, the filters aren't helping.
- **Coinbase**: beating buy-and-hold after 3+ months, including a choppy sideways stretch. That's where trend rules lose money to fees.

If either isn't true, there's no edge yet.

## Troubleshooting

- **`HTTP Error 429` or `403` from copy.top**: add the free `COPYTOP_KEY`.
- **`0 new FOMO alerts` for hours**: normal at quiet times. The log also counts ignored alerts and why. If most say `under 2 FOMO traders`, the buyers were mostly pump.fun wallets; set `MEME_MIN_FOMO_BUYERS` to 1 to let more through.
- **Most skips say `already up ...% since the alert`**: copy.top and DEX Screener may count market cap differently. Compare `mcap_at_alert` and `mcap_seen` in `meme_signals.csv`, and raise `MEME_MAX_CHASE` if they're off.
- **Runs stopped**: open Actions → paper-bot and turn it back on. GitHub pauses schedules in repos with no activity for 60 days.
- **Want faster than 5 minutes**: run `python3 paperbot.py loop` on an always-on computer. It checks every 60 seconds, and the logs stay on that computer.

## Known limits

- copy.top is a third party, not FOMO, and isn't affiliated with it. If it changes or goes down, the meme bot stops; the Coinbase bot keeps going.
- The meme bot was built to the format of copy.top's live alert feed, but it couldn't be run against copy.top or DEX Screener where it was built. It was tested on made-up data in the same format, so check the first few runs' logs.
- Paper prices are the live price when the bot checks, plus 1% slippage. Real fills on thin coins can be much worse, and the price can move a lot between the alert and the check.
- Take-profits and stops are only checked every 5 minutes (later when GitHub is busy), so a coin can blow past them.
- "Rugged" means liquidity under $1,000 on two checks 10+ minutes apart, or no pool at all for 6 hours. Either counts as a total loss.
- The Coinbase backtest covers about a year. The Coinbase fee is the US entry rate (0.90%); set `CB_FEE` if yours is lower.
