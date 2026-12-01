# Coin tracker

Updated 2026-12-01 18:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2127 (each once, at first sight)
- Scam filter: 1449 pass, 678 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 233 | 225 | -23% | -25% | 191 | -47% | -57% | 98 | -52% | -68% | 30% of 227 | +55% |
| jup_trend | 1203 | 1181 | -6% | -0% | 1093 | -9% | -1% | 795 | -4% | +0% | 5% of 1181 | +83389% |
| soltracker | 750 | 729 | -22% | -47% | 644 | -36% | -59% | 347 | -34% | -61% | 12% of 729 | +72% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2127 | 2078 | -13% | -2% | 1887 | -21% | -7% | 1222 | -16% | -6% | 10% of 2080 | +48330% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 678 | 665 | -5% | -0% | 623 | -15% | -1% | 422 | -12% | -1% | 12% of 665 | +146315% |
| pass | 1449 | 1413 | -16% | -4% | 1264 | -23% | -12% | 800 | -18% | -11% | 8% of 1415 | +35% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 923 | 894 | -24% | -48% | 789 | -39% | -61% | 411 | -38% | -63% | 14% of 895 | +71% |
| yes | 1204 | 1184 | -4% | -0% | 1098 | -8% | -1% | 811 | -5% | +0% | 6% of 1185 | +83008% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 924 | 897 | -22% | -43% | 794 | -37% | -59% | 427 | -38% | -62% | 16% of 899 | +69% |
| yes | 1203 | 1181 | -6% | -0% | 1093 | -9% | -1% | 795 | -4% | +0% | 5% of 1181 | +83389% |
