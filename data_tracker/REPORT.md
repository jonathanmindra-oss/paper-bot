# Coin tracker

Updated 2026-12-15 10:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 11179 (each once, at first sight)
- Scam filter: 8064 pass, 3115 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3465 | 3463 | -14% | -2% | 3439 | -25% | -10% | 3337 | -28% | -18% | 18% of 3463 | +26548% |
| soltracker | 6695 | 6681 | -19% | -51% | 6604 | -31% | -61% | 6213 | -36% | -65% | 16% of 6685 | +106% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 11179 | 11159 | -17% | -33% | 11059 | -29% | -54% | 10567 | -33% | -60% | 18% of 11167 | +8323% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3115 | 3111 | -11% | -17% | 3073 | -37% | -57% | 2901 | -39% | -63% | 23% of 3112 | +29735% |
| pass | 8064 | 8048 | -19% | -37% | 7986 | -25% | -54% | 7666 | -31% | -59% | 16% of 8055 | +82% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7861 | 7846 | -20% | -51% | 7764 | -32% | -61% | 7352 | -37% | -65% | 17% of 7851 | +100% |
| yes | 3318 | 3313 | -8% | -1% | 3295 | -20% | -5% | 3215 | -24% | -11% | 21% of 3316 | +27702% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7688 | 7670 | -17% | -46% | 7594 | -31% | -58% | 7204 | -35% | -63% | 19% of 7678 | +100% |
| yes | 3465 | 3463 | -14% | -2% | 3439 | -25% | -10% | 3337 | -28% | -18% | 18% of 3463 | +26548% |
