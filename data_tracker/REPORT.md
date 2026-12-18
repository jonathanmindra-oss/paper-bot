# Coin tracker

Updated 2026-12-18 03:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 12908 (each once, at first sight)
- Scam filter: 9190 pass, 3718 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3807 | 3803 | -16% | -3% | 3756 | -27% | -14% | 3684 | -31% | -24% | 19% of 3803 | +24313% |
| soltracker | 8098 | 8061 | -19% | -51% | 7935 | -30% | -61% | 7574 | -36% | -65% | 16% of 8068 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 12908 | 12863 | -17% | -38% | 12692 | -29% | -56% | 12264 | -34% | -61% | 18% of 12874 | +7266% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3718 | 3700 | -12% | -28% | 3658 | -38% | -60% | 3514 | -41% | -65% | 23% of 3704 | +24993% |
| pass | 9190 | 9163 | -19% | -40% | 9034 | -25% | -55% | 8750 | -31% | -60% | 16% of 9170 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9348 | 9309 | -20% | -51% | 9176 | -31% | -61% | 8799 | -37% | -65% | 17% of 9317 | +103% |
| yes | 3560 | 3554 | -10% | -1% | 3516 | -21% | -6% | 3465 | -26% | -12% | 22% of 3557 | +25965% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9075 | 9034 | -17% | -48% | 8910 | -29% | -59% | 8554 | -35% | -63% | 18% of 9045 | +103% |
| yes | 3807 | 3803 | -16% | -3% | 3756 | -27% | -14% | 3684 | -31% | -24% | 19% of 3803 | +24313% |
