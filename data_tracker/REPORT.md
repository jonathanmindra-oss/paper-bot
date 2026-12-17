# Coin tracker

Updated 2026-12-17 17:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 12581 (each once, at first sight)
- Scam filter: 8953 pass, 3628 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3731 | 3726 | -16% | -3% | 3704 | -26% | -13% | 3621 | -30% | -22% | 19% of 3726 | +24654% |
| soltracker | 7844 | 7810 | -18% | -51% | 7722 | -30% | -61% | 7337 | -35% | -65% | 16% of 7817 | +110% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 12581 | 12538 | -16% | -37% | 12428 | -28% | -55% | 11966 | -33% | -61% | 18% of 12549 | +7419% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3628 | 3616 | -11% | -26% | 3577 | -38% | -60% | 3402 | -41% | -64% | 23% of 3620 | +25556% |
| pass | 8953 | 8922 | -19% | -39% | 8851 | -24% | -54% | 8564 | -31% | -59% | 16% of 8929 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9078 | 9042 | -19% | -51% | 8949 | -31% | -61% | 8546 | -37% | -65% | 17% of 9050 | +104% |
| yes | 3503 | 3496 | -9% | -1% | 3479 | -21% | -5% | 3420 | -25% | -12% | 22% of 3499 | +26240% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8824 | 8786 | -17% | -47% | 8698 | -29% | -59% | 8319 | -35% | -63% | 18% of 8797 | +104% |
| yes | 3731 | 3726 | -16% | -3% | 3704 | -26% | -13% | 3621 | -30% | -22% | 19% of 3726 | +24654% |
