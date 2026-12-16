# Coin tracker

Updated 2026-12-16 06:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 11725 (each once, at first sight)
- Scam filter: 8407 pass, 3318 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3580 | 3580 | -15% | -3% | 3550 | -25% | -12% | 3448 | -29% | -19% | 18% of 3580 | +25720% |
| soltracker | 7132 | 7113 | -18% | -51% | 7012 | -30% | -61% | 6635 | -37% | -65% | 16% of 7119 | +110% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 11725 | 11702 | -16% | -35% | 11571 | -28% | -55% | 11098 | -34% | -60% | 18% of 11712 | +7961% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3318 | 3310 | -10% | -20% | 3266 | -38% | -58% | 3087 | -40% | -64% | 23% of 3313 | +27986% |
| pass | 8407 | 8392 | -19% | -38% | 8305 | -24% | -54% | 8011 | -32% | -59% | 16% of 8399 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 8331 | 8311 | -19% | -51% | 8202 | -31% | -61% | 7796 | -38% | -65% | 17% of 8318 | +104% |
| yes | 3394 | 3391 | -9% | -1% | 3369 | -20% | -5% | 3302 | -25% | -11% | 21% of 3394 | +27095% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8119 | 8096 | -16% | -47% | 7995 | -29% | -58% | 7624 | -36% | -63% | 19% of 8106 | +104% |
| yes | 3580 | 3580 | -15% | -3% | 3550 | -25% | -12% | 3448 | -29% | -19% | 18% of 3580 | +25720% |
