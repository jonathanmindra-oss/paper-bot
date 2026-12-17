# Coin tracker

Updated 2026-12-17 11:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 12446 (each once, at first sight)
- Scam filter: 8862 pass, 3584 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3705 | 3704 | -15% | -3% | 3693 | -26% | -13% | 3595 | -30% | -22% | 19% of 3704 | +24727% |
| soltracker | 7735 | 7710 | -18% | -51% | 7634 | -30% | -61% | 7216 | -35% | -65% | 16% of 7717 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 12446 | 12416 | -16% | -36% | 12333 | -28% | -55% | 11819 | -33% | -61% | 18% of 12427 | +7475% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3584 | 3571 | -11% | -25% | 3542 | -38% | -60% | 3348 | -40% | -64% | 23% of 3575 | +25815% |
| pass | 8862 | 8845 | -19% | -39% | 8791 | -24% | -54% | 8471 | -30% | -59% | 16% of 8852 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 8963 | 8937 | -19% | -51% | 8860 | -31% | -61% | 8418 | -36% | -65% | 17% of 8945 | +103% |
| yes | 3483 | 3479 | -9% | -1% | 3473 | -21% | -5% | 3401 | -25% | -12% | 22% of 3482 | +26286% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8715 | 8686 | -17% | -47% | 8614 | -29% | -59% | 8198 | -35% | -63% | 18% of 8697 | +103% |
| yes | 3705 | 3704 | -15% | -3% | 3693 | -26% | -13% | 3595 | -30% | -22% | 19% of 3704 | +24727% |
