# Coin tracker

Updated 2026-12-17 17:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 12583 (each once, at first sight)
- Scam filter: 8955 pass, 3628 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3733 | 3729 | -16% | -3% | 3704 | -26% | -13% | 3622 | -30% | -22% | 19% of 3729 | +24654% |
| soltracker | 7844 | 7810 | -18% | -51% | 7722 | -30% | -61% | 7337 | -35% | -65% | 16% of 7817 | +110% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 12583 | 12541 | -16% | -37% | 12428 | -28% | -55% | 11967 | -33% | -61% | 18% of 12552 | +7419% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3628 | 3616 | -11% | -26% | 3577 | -38% | -60% | 3402 | -41% | -64% | 23% of 3620 | +25556% |
| pass | 8955 | 8925 | -19% | -39% | 8851 | -24% | -54% | 8565 | -31% | -59% | 16% of 8932 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9079 | 9043 | -19% | -51% | 8949 | -31% | -61% | 8546 | -37% | -65% | 17% of 9051 | +104% |
| yes | 3504 | 3498 | -9% | -1% | 3479 | -21% | -5% | 3421 | -25% | -12% | 22% of 3501 | +26240% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8824 | 8786 | -17% | -47% | 8698 | -29% | -59% | 8319 | -35% | -63% | 18% of 8797 | +104% |
| yes | 3733 | 3729 | -16% | -3% | 3704 | -26% | -13% | 3622 | -30% | -22% | 19% of 3729 | +24654% |
