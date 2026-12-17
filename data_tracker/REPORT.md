# Coin tracker

Updated 2026-12-17 20:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 12690 (each once, at first sight)
- Scam filter: 9032 pass, 3658 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3756 | 3750 | -16% | -3% | 3719 | -26% | -13% | 3640 | -30% | -22% | 19% of 3750 | +24554% |
| soltracker | 7929 | 7905 | -18% | -51% | 7774 | -30% | -61% | 7426 | -36% | -65% | 16% of 7912 | +110% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 12690 | 12656 | -17% | -37% | 12495 | -28% | -55% | 12073 | -34% | -61% | 18% of 12667 | +7380% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3658 | 3650 | -11% | -27% | 3595 | -38% | -60% | 3446 | -41% | -64% | 23% of 3654 | +25429% |
| pass | 9032 | 9006 | -19% | -39% | 8900 | -24% | -54% | 8627 | -31% | -60% | 16% of 9013 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9171 | 9144 | -20% | -51% | 9004 | -31% | -61% | 8638 | -37% | -65% | 17% of 9152 | +104% |
| yes | 3519 | 3512 | -10% | -1% | 3491 | -21% | -6% | 3435 | -25% | -12% | 22% of 3515 | +26150% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8908 | 8880 | -17% | -48% | 8750 | -29% | -59% | 8407 | -35% | -63% | 18% of 8891 | +104% |
| yes | 3756 | 3750 | -16% | -3% | 3719 | -26% | -13% | 3640 | -30% | -22% | 19% of 3750 | +24554% |
