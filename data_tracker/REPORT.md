# Coin tracker

Updated 2026-12-01 21:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2262 (each once, at first sight)
- Scam filter: 1553 pass, 709 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 265 | 249 | -18% | -23% | 213 | -46% | -55% | 118 | -51% | -68% | 28% of 251 | +56% |
| jup_trend | 1253 | 1241 | -7% | -0% | 1162 | -10% | -1% | 896 | -6% | +0% | 5% of 1241 | +78438% |
| soltracker | 807 | 783 | -19% | -46% | 695 | -36% | -59% | 420 | -36% | -61% | 11% of 783 | +70% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2262 | 2214 | -12% | -2% | 2017 | -21% | -7% | 1406 | -18% | -7% | 10% of 2216 | +45217% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 709 | 698 | -4% | -0% | 650 | -16% | -2% | 482 | -13% | -1% | 12% of 698 | +140238% |
| pass | 1553 | 1516 | -15% | -5% | 1367 | -24% | -13% | 924 | -20% | -13% | 9% of 1518 | +35% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1005 | 973 | -21% | -47% | 852 | -39% | -60% | 500 | -40% | -63% | 13% of 974 | +70% |
| yes | 1257 | 1241 | -4% | -0% | 1165 | -8% | -1% | 906 | -6% | -0% | 7% of 1242 | +78235% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1009 | 973 | -18% | -42% | 855 | -37% | -58% | 510 | -39% | -61% | 15% of 975 | +68% |
| yes | 1253 | 1241 | -7% | -0% | 1162 | -10% | -1% | 896 | -6% | +0% | 5% of 1241 | +78438% |
