# Coin tracker

Updated 2026-12-17 21:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 12702 (each once, at first sight)
- Scam filter: 9040 pass, 3662 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3757 | 3752 | -16% | -3% | 3719 | -26% | -13% | 3648 | -30% | -22% | 19% of 3752 | +24554% |
| soltracker | 7940 | 7922 | -18% | -51% | 7788 | -30% | -61% | 7435 | -36% | -65% | 16% of 7929 | +110% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 12702 | 12675 | -17% | -37% | 12509 | -28% | -55% | 12090 | -34% | -61% | 18% of 12686 | +7371% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3662 | 3654 | -11% | -27% | 3602 | -38% | -60% | 3450 | -41% | -64% | 23% of 3658 | +25380% |
| pass | 9040 | 9021 | -19% | -39% | 8907 | -24% | -54% | 8640 | -31% | -60% | 16% of 9028 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9183 | 9162 | -19% | -51% | 9018 | -31% | -61% | 8650 | -37% | -65% | 17% of 9170 | +104% |
| yes | 3519 | 3513 | -10% | -1% | 3491 | -21% | -6% | 3440 | -25% | -12% | 22% of 3516 | +26150% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8919 | 8897 | -17% | -48% | 8764 | -29% | -59% | 8416 | -35% | -63% | 18% of 8908 | +104% |
| yes | 3757 | 3752 | -16% | -3% | 3719 | -26% | -13% | 3648 | -30% | -22% | 19% of 3752 | +24554% |
