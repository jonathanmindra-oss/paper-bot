# Coin tracker

Updated 2026-12-31 03:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20752 (each once, at first sight)
- Scam filter: 14166 pass, 6586 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5360 | 5357 | -18% | -12% | 5327 | -31% | -41% | 5232 | -36% | -58% | 23% of 5357 | +17880% |
| soltracker | 14487 | 14465 | -20% | -51% | 14380 | -34% | -60% | 14041 | -37% | -64% | 16% of 14472 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20752 | 20723 | -19% | -44% | 20609 | -32% | -58% | 20181 | -36% | -63% | 18% of 20734 | +4694% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6586 | 6577 | -15% | -41% | 6551 | -40% | -60% | 6400 | -43% | -65% | 23% of 6581 | +14003% |
| pass | 14166 | 14146 | -20% | -44% | 14058 | -29% | -56% | 13781 | -33% | -62% | 16% of 14153 | +355% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16143 | 16120 | -21% | -51% | 16030 | -35% | -60% | 15664 | -38% | -65% | 17% of 16128 | +98% |
| yes | 4609 | 4603 | -11% | -2% | 4579 | -24% | -12% | 4517 | -28% | -21% | 25% of 4606 | +20784% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15366 | 15340 | -19% | -48% | 15256 | -33% | -58% | 14923 | -36% | -63% | 17% of 15351 | +98% |
| yes | 5360 | 5357 | -18% | -12% | 5327 | -31% | -41% | 5232 | -36% | -58% | 23% of 5357 | +17880% |
