# Coin tracker

Updated 2026-12-17 10:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 12414 (each once, at first sight)
- Scam filter: 8846 pass, 3568 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3704 | 3701 | -15% | -3% | 3687 | -26% | -13% | 3591 | -30% | -22% | 19% of 3701 | +24767% |
| soltracker | 7704 | 7680 | -18% | -51% | 7599 | -30% | -61% | 7196 | -35% | -65% | 16% of 7686 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 12414 | 12385 | -16% | -36% | 12292 | -28% | -55% | 11796 | -33% | -61% | 18% of 12395 | +7500% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3568 | 3561 | -11% | -25% | 3526 | -38% | -60% | 3342 | -40% | -64% | 23% of 3564 | +25931% |
| pass | 8846 | 8824 | -19% | -39% | 8766 | -24% | -54% | 8454 | -30% | -59% | 16% of 8831 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 8932 | 8907 | -19% | -51% | 8824 | -31% | -61% | 8397 | -36% | -65% | 17% of 8914 | +103% |
| yes | 3482 | 3478 | -9% | -1% | 3468 | -21% | -5% | 3399 | -25% | -12% | 22% of 3481 | +26324% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8684 | 8658 | -17% | -47% | 8579 | -29% | -59% | 8179 | -35% | -63% | 18% of 8668 | +103% |
| yes | 3704 | 3701 | -15% | -3% | 3687 | -26% | -13% | 3591 | -30% | -22% | 19% of 3701 | +24767% |
