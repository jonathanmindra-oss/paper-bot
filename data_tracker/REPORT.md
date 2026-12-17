# Coin tracker

Updated 2026-12-17 13:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 12473 (each once, at first sight)
- Scam filter: 8883 pass, 3590 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3711 | 3709 | -15% | -3% | 3697 | -26% | -13% | 3601 | -30% | -22% | 19% of 3709 | +24700% |
| soltracker | 7756 | 7737 | -18% | -51% | 7654 | -30% | -61% | 7243 | -35% | -65% | 16% of 7744 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 12473 | 12448 | -16% | -36% | 12356 | -28% | -55% | 11852 | -33% | -61% | 18% of 12459 | +7461% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3590 | 3584 | -11% | -25% | 3550 | -38% | -60% | 3364 | -40% | -64% | 23% of 3588 | +25757% |
| pass | 8883 | 8864 | -19% | -39% | 8806 | -24% | -54% | 8488 | -30% | -59% | 16% of 8871 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 8985 | 8965 | -19% | -51% | 8881 | -31% | -61% | 8446 | -36% | -65% | 17% of 8973 | +103% |
| yes | 3488 | 3483 | -9% | -1% | 3475 | -21% | -5% | 3406 | -25% | -12% | 22% of 3486 | +26271% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8736 | 8713 | -17% | -47% | 8633 | -29% | -59% | 8225 | -35% | -63% | 18% of 8724 | +103% |
| yes | 3711 | 3709 | -15% | -3% | 3697 | -26% | -13% | 3601 | -30% | -22% | 19% of 3709 | +24700% |
