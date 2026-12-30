# Coin tracker

Updated 2026-12-30 02:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20177 (each once, at first sight)
- Scam filter: 13777 pass, 6400 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5224 | 5219 | -18% | -10% | 5184 | -31% | -38% | 5089 | -35% | -55% | 23% of 5219 | +18370% |
| soltracker | 14041 | 14017 | -19% | -51% | 13913 | -33% | -60% | 13537 | -37% | -64% | 16% of 14024 | +102% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20177 | 20145 | -18% | -44% | 20006 | -32% | -58% | 19539 | -36% | -63% | 18% of 20156 | +4833% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6400 | 6392 | -14% | -40% | 6348 | -40% | -61% | 6156 | -43% | -65% | 23% of 6396 | +14448% |
| pass | 13777 | 13753 | -20% | -44% | 13658 | -28% | -56% | 13383 | -32% | -61% | 16% of 13760 | +363% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15662 | 15637 | -21% | -51% | 15522 | -35% | -61% | 15130 | -38% | -65% | 17% of 15645 | +99% |
| yes | 4515 | 4508 | -11% | -2% | 4484 | -24% | -11% | 4409 | -28% | -20% | 24% of 4511 | +21223% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14927 | 14900 | -18% | -49% | 14796 | -33% | -59% | 14424 | -36% | -63% | 17% of 14911 | +100% |
| yes | 5224 | 5219 | -18% | -10% | 5184 | -31% | -38% | 5089 | -35% | -55% | 23% of 5219 | +18370% |
