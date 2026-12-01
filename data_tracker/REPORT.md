# Coin tracker

Updated 2026-12-01 21:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2266 (each once, at first sight)
- Scam filter: 1557 pass, 709 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 267 | 254 | -19% | -24% | 215 | -46% | -55% | 119 | -52% | -68% | 28% of 256 | +55% |
| jup_trend | 1255 | 1242 | -7% | -0% | 1164 | -10% | -1% | 897 | -6% | -0% | 5% of 1242 | +78303% |
| soltracker | 807 | 783 | -19% | -46% | 695 | -36% | -59% | 420 | -36% | -61% | 11% of 783 | +70% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2266 | 2219 | -12% | -2% | 2021 | -21% | -7% | 1407 | -18% | -7% | 10% of 2221 | +45128% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 709 | 700 | -4% | -0% | 651 | -16% | -2% | 482 | -13% | -1% | 12% of 700 | +140023% |
| pass | 1557 | 1519 | -15% | -5% | 1370 | -24% | -13% | 925 | -20% | -13% | 9% of 1521 | +35% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1005 | 976 | -21% | -47% | 853 | -39% | -60% | 501 | -40% | -63% | 13% of 977 | +70% |
| yes | 1261 | 1243 | -4% | -0% | 1168 | -8% | -1% | 906 | -6% | -0% | 7% of 1244 | +78034% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1011 | 977 | -18% | -42% | 857 | -37% | -58% | 510 | -39% | -61% | 15% of 979 | +68% |
| yes | 1255 | 1242 | -7% | -0% | 1164 | -10% | -1% | 897 | -6% | -0% | 5% of 1242 | +78303% |
