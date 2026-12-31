# Coin tracker

Updated 2026-12-31 03:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20760 (each once, at first sight)
- Scam filter: 14172 pass, 6588 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5362 | 5357 | -18% | -12% | 5327 | -31% | -41% | 5233 | -36% | -58% | 23% of 5357 | +17880% |
| soltracker | 14493 | 14472 | -20% | -51% | 14380 | -34% | -60% | 14047 | -37% | -64% | 16% of 14479 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20760 | 20730 | -19% | -44% | 20609 | -32% | -58% | 20188 | -36% | -63% | 18% of 20741 | +4694% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6588 | 6580 | -15% | -41% | 6551 | -40% | -60% | 6402 | -43% | -65% | 23% of 6584 | +14003% |
| pass | 14172 | 14150 | -20% | -44% | 14058 | -29% | -56% | 13786 | -33% | -62% | 16% of 14157 | +355% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16149 | 16126 | -21% | -51% | 16030 | -35% | -60% | 15671 | -38% | -65% | 17% of 16134 | +98% |
| yes | 4611 | 4604 | -11% | -2% | 4579 | -24% | -12% | 4517 | -28% | -21% | 25% of 4607 | +20784% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15372 | 15347 | -19% | -48% | 15256 | -33% | -58% | 14929 | -36% | -63% | 17% of 15358 | +98% |
| yes | 5362 | 5357 | -18% | -12% | 5327 | -31% | -41% | 5233 | -36% | -58% | 23% of 5357 | +17880% |
