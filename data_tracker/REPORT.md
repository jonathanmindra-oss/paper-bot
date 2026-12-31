# Coin tracker

Updated 2026-12-31 10:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20901 (each once, at first sight)
- Scam filter: 14263 pass, 6638 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5391 | 5386 | -19% | -12% | 5363 | -32% | -42% | 5255 | -35% | -58% | 23% of 5386 | +17760% |
| soltracker | 14608 | 14579 | -19% | -51% | 14488 | -34% | -60% | 14160 | -37% | -64% | 16% of 14586 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20901 | 20863 | -18% | -44% | 20752 | -32% | -58% | 20321 | -36% | -63% | 18% of 20874 | +4662% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6638 | 6623 | -15% | -41% | 6584 | -40% | -60% | 6457 | -43% | -65% | 23% of 6627 | +13933% |
| pass | 14263 | 14240 | -20% | -44% | 14168 | -29% | -56% | 13864 | -32% | -62% | 16% of 14247 | +353% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16270 | 16240 | -20% | -51% | 16143 | -35% | -60% | 15789 | -38% | -65% | 17% of 16248 | +98% |
| yes | 4631 | 4623 | -11% | -2% | 4609 | -25% | -12% | 4532 | -27% | -22% | 25% of 4626 | +20649% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15484 | 15451 | -18% | -48% | 15363 | -33% | -58% | 15040 | -36% | -63% | 17% of 15462 | +98% |
| yes | 5391 | 5386 | -19% | -12% | 5363 | -32% | -42% | 5255 | -35% | -58% | 23% of 5386 | +17760% |
