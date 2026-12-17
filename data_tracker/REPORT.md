# Coin tracker

Updated 2026-12-17 18:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 12620 (each once, at first sight)
- Scam filter: 8980 pass, 3640 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3739 | 3733 | -16% | -3% | 3709 | -26% | -13% | 3628 | -30% | -22% | 19% of 3733 | +24620% |
| soltracker | 7876 | 7837 | -18% | -51% | 7739 | -30% | -61% | 7364 | -36% | -65% | 16% of 7844 | +110% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 12620 | 12572 | -17% | -37% | 12450 | -28% | -55% | 12000 | -33% | -61% | 18% of 12583 | +7406% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3640 | 3624 | -11% | -26% | 3584 | -38% | -60% | 3415 | -41% | -64% | 23% of 3628 | +25506% |
| pass | 8980 | 8948 | -19% | -39% | 8866 | -24% | -54% | 8585 | -31% | -59% | 16% of 8955 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9113 | 9071 | -19% | -51% | 8967 | -31% | -61% | 8574 | -37% | -65% | 17% of 9079 | +104% |
| yes | 3507 | 3501 | -9% | -1% | 3483 | -21% | -5% | 3426 | -25% | -12% | 22% of 3504 | +26210% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8855 | 8813 | -17% | -47% | 8715 | -29% | -59% | 8346 | -35% | -63% | 18% of 8824 | +104% |
| yes | 3739 | 3733 | -16% | -3% | 3709 | -26% | -13% | 3628 | -30% | -22% | 19% of 3733 | +24620% |
