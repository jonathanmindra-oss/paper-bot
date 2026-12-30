# Coin tracker

Updated 2026-12-30 01:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20156 (each once, at first sight)
- Scam filter: 13760 pass, 6396 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5219 | 5215 | -18% | -10% | 5179 | -31% | -38% | 5087 | -35% | -56% | 23% of 5215 | +18388% |
| soltracker | 14024 | 13994 | -19% | -51% | 13883 | -33% | -60% | 13518 | -37% | -64% | 16% of 14001 | +102% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20156 | 20118 | -18% | -44% | 19971 | -32% | -58% | 19518 | -36% | -63% | 18% of 20129 | +4841% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6396 | 6382 | -14% | -40% | 6334 | -40% | -61% | 6152 | -43% | -65% | 23% of 6386 | +14480% |
| pass | 13760 | 13736 | -20% | -44% | 13637 | -28% | -56% | 13366 | -32% | -61% | 16% of 13743 | +363% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15645 | 15615 | -20% | -51% | 15493 | -35% | -61% | 15111 | -38% | -65% | 17% of 15623 | +99% |
| yes | 4511 | 4503 | -11% | -2% | 4478 | -24% | -11% | 4407 | -28% | -20% | 24% of 4506 | +21251% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14911 | 14877 | -18% | -49% | 14766 | -33% | -59% | 14405 | -36% | -63% | 17% of 14888 | +100% |
| yes | 5219 | 5215 | -18% | -10% | 5179 | -31% | -38% | 5087 | -35% | -56% | 23% of 5215 | +18388% |
