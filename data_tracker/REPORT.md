# Coin tracker

Updated 2026-12-01 19:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2171 (each once, at first sight)
- Scam filter: 1481 pass, 690 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 242 | 233 | -21% | -25% | 202 | -47% | -57% | 104 | -52% | -68% | 29% of 235 | +55% |
| jup_trend | 1224 | 1207 | -6% | -0% | 1114 | -9% | -1% | 835 | -5% | +0% | 5% of 1207 | +81818% |
| soltracker | 764 | 750 | -20% | -46% | 657 | -36% | -59% | 367 | -36% | -61% | 12% of 750 | +72% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2171 | 2131 | -12% | -2% | 1926 | -21% | -7% | 1286 | -17% | -7% | 10% of 2133 | +47352% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 690 | 680 | -5% | -0% | 633 | -15% | -1% | 445 | -12% | -1% | 12% of 680 | +144004% |
| pass | 1481 | 1451 | -15% | -5% | 1293 | -24% | -13% | 841 | -19% | -12% | 8% of 1453 | +35% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 949 | 924 | -23% | -47% | 809 | -39% | -61% | 434 | -38% | -63% | 14% of 925 | +70% |
| yes | 1222 | 1207 | -4% | -0% | 1117 | -8% | -1% | 852 | -5% | +0% | 6% of 1208 | +81597% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 947 | 924 | -20% | -43% | 812 | -38% | -59% | 451 | -38% | -62% | 15% of 926 | +68% |
| yes | 1224 | 1207 | -6% | -0% | 1114 | -9% | -1% | 835 | -5% | +0% | 5% of 1207 | +81818% |
