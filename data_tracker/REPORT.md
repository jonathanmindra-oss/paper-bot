# Coin tracker

Updated 2026-12-31 10:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20890 (each once, at first sight)
- Scam filter: 14256 pass, 6634 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5390 | 5383 | -18% | -12% | 5362 | -32% | -42% | 5254 | -35% | -58% | 23% of 5383 | +17763% |
| soltracker | 14598 | 14566 | -19% | -51% | 14488 | -34% | -60% | 14160 | -37% | -64% | 16% of 14573 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20890 | 20848 | -18% | -44% | 20751 | -32% | -58% | 20320 | -36% | -63% | 18% of 20859 | +4662% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6634 | 6619 | -15% | -41% | 6584 | -40% | -60% | 6457 | -43% | -65% | 23% of 6623 | +13933% |
| pass | 14256 | 14229 | -20% | -44% | 14167 | -29% | -56% | 13863 | -32% | -62% | 16% of 14236 | +353% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16260 | 16227 | -20% | -51% | 16143 | -35% | -60% | 15788 | -38% | -65% | 17% of 16235 | +98% |
| yes | 4630 | 4621 | -11% | -2% | 4608 | -25% | -12% | 4532 | -27% | -22% | 25% of 4624 | +20654% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15474 | 15439 | -18% | -48% | 15363 | -33% | -58% | 15040 | -36% | -63% | 17% of 15450 | +98% |
| yes | 5390 | 5383 | -18% | -12% | 5362 | -32% | -42% | 5254 | -35% | -58% | 23% of 5383 | +17763% |
