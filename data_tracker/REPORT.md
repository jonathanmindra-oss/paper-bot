# Coin tracker

Updated 2026-12-01 13:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1935 (each once, at first sight)
- Scam filter: 1302 pass, 633 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 205 | 195 | -26% | -33% | 161 | -47% | -60% | 75 | -50% | -66% | 29% of 197 | +56% |
| jup_trend | 1120 | 1096 | -4% | -0% | 1059 | -9% | -1% | 654 | -5% | +0% | 4% of 1096 | +86066% |
| soltracker | 657 | 644 | -21% | -46% | 582 | -34% | -59% | 232 | -32% | -62% | 12% of 644 | +74% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1935 | 1894 | -12% | -2% | 1765 | -19% | -6% | 949 | -14% | -5% | 9% of 1896 | +51668% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 633 | 627 | -5% | -0% | 582 | -14% | -1% | 339 | -10% | -1% | 12% of 627 | +156619% |
| pass | 1302 | 1267 | -15% | -4% | 1183 | -22% | -11% | 610 | -17% | -9% | 8% of 1269 | +35% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 810 | 792 | -24% | -49% | 709 | -37% | -60% | 281 | -35% | -63% | 14% of 793 | +73% |
| yes | 1125 | 1102 | -2% | -0% | 1056 | -7% | -1% | 668 | -6% | +0% | 6% of 1103 | +86309% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 815 | 798 | -22% | -44% | 706 | -36% | -59% | 295 | -36% | -63% | 16% of 800 | +71% |
| yes | 1120 | 1096 | -4% | -0% | 1059 | -9% | -1% | 654 | -5% | +0% | 4% of 1096 | +86066% |
