# Coin tracker

Updated 2026-12-17 15:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 12530 (each once, at first sight)
- Scam filter: 8918 pass, 3612 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3721 | 3718 | -16% | -3% | 3703 | -26% | -13% | 3611 | -30% | -22% | 19% of 3718 | +24660% |
| soltracker | 7803 | 7772 | -18% | -51% | 7691 | -30% | -61% | 7296 | -35% | -65% | 16% of 7779 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 12530 | 12492 | -16% | -36% | 12397 | -28% | -55% | 11915 | -33% | -61% | 18% of 12503 | +7437% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3612 | 3595 | -11% | -26% | 3563 | -38% | -60% | 3388 | -41% | -64% | 23% of 3599 | +25663% |
| pass | 8918 | 8897 | -19% | -39% | 8834 | -24% | -54% | 8527 | -30% | -59% | 16% of 8904 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9034 | 9002 | -19% | -51% | 8918 | -31% | -61% | 8502 | -37% | -65% | 17% of 9010 | +103% |
| yes | 3496 | 3490 | -9% | -1% | 3479 | -21% | -5% | 3413 | -25% | -12% | 22% of 3493 | +26240% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8783 | 8748 | -17% | -47% | 8668 | -29% | -59% | 8278 | -35% | -63% | 18% of 8759 | +103% |
| yes | 3721 | 3718 | -16% | -3% | 3703 | -26% | -13% | 3611 | -30% | -22% | 19% of 3718 | +24660% |
