# Coin tracker

Updated 2026-12-03 14:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3749 (each once, at first sight)
- Scam filter: 2633 pass, 1116 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 575 | 558 | -5% | -27% | 502 | -40% | -57% | 350 | -47% | -69% | 32% of 562 | +91% |
| jup_trend | 1750 | 1745 | -8% | -0% | 1708 | -11% | -2% | 1463 | -13% | -2% | 9% of 1745 | +53383% |
| soltracker | 1538 | 1514 | -11% | -50% | 1440 | -16% | -59% | 1079 | -32% | -62% | 12% of 1514 | +134% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3749 | 3703 | -9% | -6% | 3540 | -16% | -24% | 2807 | -23% | -31% | 13% of 3707 | +25820% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1116 | 1099 | -1% | -1% | 1054 | -23% | -7% | 853 | -21% | -10% | 15% of 1099 | +86533% |
| pass | 2633 | 2604 | -12% | -10% | 2486 | -13% | -33% | 1954 | -24% | -41% | 12% of 2608 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1948 | 1917 | -12% | -50% | 1805 | -22% | -61% | 1337 | -36% | -64% | 15% of 1918 | +124% |
| yes | 1801 | 1786 | -6% | -0% | 1735 | -10% | -2% | 1470 | -11% | -2% | 11% of 1789 | +52553% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1999 | 1958 | -10% | -46% | 1832 | -20% | -58% | 1344 | -34% | -62% | 17% of 1962 | +123% |
| yes | 1750 | 1745 | -8% | -0% | 1708 | -11% | -2% | 1463 | -13% | -2% | 9% of 1745 | +53383% |
