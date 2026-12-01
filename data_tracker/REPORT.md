# Coin tracker

Updated 2026-12-01 21:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2263 (each once, at first sight)
- Scam filter: 1554 pass, 709 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 265 | 251 | -18% | -24% | 213 | -46% | -55% | 118 | -51% | -68% | 28% of 253 | +56% |
| jup_trend | 1254 | 1242 | -7% | -0% | 1163 | -10% | -1% | 896 | -6% | +0% | 5% of 1242 | +78371% |
| soltracker | 807 | 783 | -19% | -46% | 695 | -36% | -59% | 420 | -36% | -61% | 11% of 783 | +70% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2263 | 2216 | -12% | -2% | 2018 | -21% | -7% | 1406 | -18% | -7% | 10% of 2218 | +45195% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 709 | 698 | -4% | -0% | 651 | -16% | -2% | 482 | -13% | -1% | 12% of 698 | +140023% |
| pass | 1554 | 1518 | -15% | -5% | 1367 | -24% | -13% | 924 | -20% | -13% | 9% of 1520 | +35% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1005 | 974 | -21% | -47% | 852 | -39% | -60% | 500 | -40% | -63% | 13% of 975 | +70% |
| yes | 1258 | 1242 | -4% | -0% | 1166 | -8% | -1% | 906 | -6% | -0% | 7% of 1243 | +78168% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1009 | 974 | -18% | -42% | 855 | -37% | -58% | 510 | -39% | -61% | 15% of 976 | +68% |
| yes | 1254 | 1242 | -7% | -0% | 1163 | -10% | -1% | 896 | -6% | +0% | 5% of 1242 | +78371% |
