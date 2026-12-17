# Coin tracker

Updated 2026-12-17 15:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 12518 (each once, at first sight)
- Scam filter: 8912 pass, 3606 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3719 | 3715 | -16% | -3% | 3701 | -26% | -13% | 3610 | -30% | -22% | 18% of 3715 | +24674% |
| soltracker | 7793 | 7772 | -18% | -51% | 7682 | -30% | -61% | 7282 | -35% | -65% | 16% of 7779 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 12518 | 12489 | -16% | -36% | 12387 | -28% | -55% | 11900 | -33% | -61% | 18% of 12500 | +7443% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3606 | 3595 | -11% | -26% | 3561 | -38% | -60% | 3380 | -40% | -64% | 23% of 3599 | +25677% |
| pass | 8912 | 8894 | -19% | -39% | 8826 | -24% | -54% | 8520 | -30% | -59% | 16% of 8901 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9024 | 9001 | -19% | -51% | 8909 | -31% | -61% | 8488 | -37% | -65% | 17% of 9009 | +103% |
| yes | 3494 | 3488 | -9% | -1% | 3478 | -21% | -5% | 3412 | -25% | -12% | 22% of 3491 | +26248% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8773 | 8748 | -17% | -47% | 8660 | -29% | -59% | 8264 | -35% | -63% | 18% of 8759 | +103% |
| yes | 3719 | 3715 | -16% | -3% | 3701 | -26% | -13% | 3610 | -30% | -22% | 18% of 3715 | +24674% |
