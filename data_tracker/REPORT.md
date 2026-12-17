# Coin tracker

Updated 2026-12-17 01:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 12238 (each once, at first sight)
- Scam filter: 8735 pass, 3503 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3677 | 3670 | -15% | -3% | 3633 | -26% | -12% | 3558 | -30% | -21% | 18% of 3670 | +25134% |
| soltracker | 7551 | 7529 | -18% | -51% | 7400 | -30% | -61% | 7047 | -35% | -65% | 16% of 7535 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 12238 | 12205 | -16% | -36% | 12040 | -28% | -55% | 11614 | -33% | -60% | 18% of 12215 | +7654% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3503 | 3491 | -10% | -24% | 3436 | -39% | -59% | 3277 | -41% | -64% | 23% of 3494 | +26606% |
| pass | 8735 | 8714 | -19% | -39% | 8604 | -24% | -54% | 8337 | -30% | -59% | 16% of 8721 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 8776 | 8754 | -19% | -51% | 8610 | -31% | -61% | 8238 | -36% | -65% | 17% of 8761 | +103% |
| yes | 3462 | 3451 | -9% | -1% | 3430 | -20% | -5% | 3376 | -25% | -12% | 22% of 3454 | +26614% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8535 | 8509 | -17% | -47% | 8381 | -29% | -59% | 8030 | -35% | -63% | 18% of 8519 | +103% |
| yes | 3677 | 3670 | -15% | -3% | 3633 | -26% | -12% | 3558 | -30% | -21% | 18% of 3670 | +25134% |
