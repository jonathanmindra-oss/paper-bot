# Coin tracker

Updated 2026-12-01 21:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2284 (each once, at first sight)
- Scam filter: 1568 pass, 716 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 268 | 257 | -19% | -25% | 217 | -46% | -55% | 122 | -51% | -69% | 28% of 259 | +56% |
| jup_trend | 1264 | 1248 | -7% | -0% | 1169 | -10% | -1% | 903 | -6% | -0% | 5% of 1248 | +77969% |
| soltracker | 815 | 796 | -19% | -46% | 704 | -36% | -59% | 432 | -37% | -61% | 12% of 796 | +71% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2284 | 2238 | -12% | -2% | 2034 | -21% | -7% | 1425 | -18% | -8% | 10% of 2240 | +44840% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 716 | 704 | -4% | -0% | 655 | -15% | -2% | 486 | -13% | -1% | 12% of 704 | +139169% |
| pass | 1568 | 1534 | -15% | -5% | 1379 | -24% | -13% | 939 | -21% | -14% | 9% of 1536 | +35% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1014 | 989 | -21% | -47% | 863 | -39% | -60% | 514 | -40% | -63% | 13% of 990 | +70% |
| yes | 1270 | 1249 | -5% | -0% | 1171 | -8% | -1% | 911 | -6% | -0% | 7% of 1250 | +77834% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1020 | 990 | -18% | -42% | 865 | -37% | -58% | 522 | -39% | -61% | 15% of 992 | +68% |
| yes | 1264 | 1248 | -7% | -0% | 1169 | -10% | -1% | 903 | -6% | -0% | 5% of 1248 | +77969% |
