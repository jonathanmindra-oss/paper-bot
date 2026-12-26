# Coin tracker

Updated 2026-12-26 21:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 18207 (each once, at first sight)
- Scam filter: 12539 pass, 5668 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4814 | 4810 | -17% | -7% | 4779 | -30% | -31% | 4704 | -34% | -46% | 22% of 4810 | +19129% |
| soltracker | 12453 | 12412 | -19% | -51% | 12281 | -32% | -60% | 11962 | -35% | -64% | 16% of 12419 | +106% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 18207 | 18158 | -18% | -43% | 18000 | -31% | -57% | 17614 | -34% | -62% | 18% of 18169 | +5153% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5668 | 5647 | -13% | -39% | 5585 | -39% | -61% | 5461 | -41% | -65% | 23% of 5651 | +16410% |
| pass | 12539 | 12511 | -19% | -44% | 12415 | -27% | -56% | 12153 | -31% | -61% | 16% of 12518 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13973 | 13930 | -20% | -51% | 13789 | -33% | -61% | 13456 | -37% | -65% | 17% of 13938 | +102% |
| yes | 4234 | 4228 | -10% | -2% | 4211 | -23% | -9% | 4158 | -27% | -18% | 23% of 4231 | +21695% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13367 | 13322 | -18% | -49% | 13195 | -31% | -59% | 12884 | -35% | -63% | 17% of 13333 | +102% |
| yes | 4814 | 4810 | -17% | -7% | 4779 | -30% | -31% | 4704 | -34% | -46% | 22% of 4810 | +19129% |
