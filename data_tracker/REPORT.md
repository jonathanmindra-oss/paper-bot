# Coin tracker

Updated 2026-12-01 19:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2158 (each once, at first sight)
- Scam filter: 1472 pass, 686 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 241 | 231 | -21% | -25% | 201 | -47% | -57% | 104 | -52% | -68% | 29% of 233 | +54% |
| jup_trend | 1222 | 1203 | -6% | -0% | 1110 | -9% | -1% | 826 | -5% | +0% | 5% of 1203 | +82112% |
| soltracker | 754 | 750 | -20% | -46% | 657 | -36% | -59% | 356 | -35% | -61% | 12% of 750 | +72% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2158 | 2125 | -12% | -2% | 1922 | -21% | -7% | 1267 | -16% | -6% | 9% of 2127 | +47451% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 686 | 678 | -5% | -0% | 632 | -15% | -1% | 441 | -12% | -1% | 12% of 678 | +144232% |
| pass | 1472 | 1447 | -15% | -5% | 1290 | -24% | -12% | 826 | -19% | -12% | 8% of 1449 | +35% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 937 | 922 | -22% | -47% | 808 | -39% | -61% | 423 | -38% | -63% | 13% of 923 | +70% |
| yes | 1221 | 1203 | -4% | -0% | 1114 | -8% | -1% | 844 | -5% | +0% | 6% of 1204 | +81816% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 936 | 922 | -20% | -43% | 812 | -38% | -59% | 441 | -38% | -63% | 15% of 924 | +68% |
| yes | 1222 | 1203 | -6% | -0% | 1110 | -9% | -1% | 826 | -5% | +0% | 5% of 1203 | +82112% |
