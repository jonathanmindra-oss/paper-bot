# Coin tracker

Updated 2026-12-01 19:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2178 (each once, at first sight)
- Scam filter: 1487 pass, 691 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 247 | 234 | -21% | -24% | 203 | -47% | -57% | 104 | -52% | -68% | 29% of 236 | +55% |
| jup_trend | 1226 | 1212 | -6% | -0% | 1120 | -9% | -1% | 844 | -5% | +0% | 5% of 1212 | +81379% |
| soltracker | 764 | 750 | -20% | -46% | 657 | -36% | -59% | 367 | -36% | -61% | 12% of 750 | +72% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2178 | 2137 | -12% | -2% | 1933 | -21% | -7% | 1295 | -16% | -6% | 9% of 2139 | +47181% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 691 | 683 | -5% | -0% | 633 | -15% | -1% | 448 | -12% | -1% | 12% of 683 | +144004% |
| pass | 1487 | 1454 | -15% | -5% | 1300 | -24% | -13% | 847 | -19% | -12% | 8% of 1456 | +35% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 950 | 925 | -23% | -47% | 809 | -39% | -61% | 434 | -38% | -63% | 13% of 926 | +70% |
| yes | 1228 | 1212 | -4% | -0% | 1124 | -8% | -1% | 861 | -5% | +0% | 6% of 1213 | +81089% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 952 | 925 | -20% | -43% | 813 | -38% | -59% | 451 | -38% | -62% | 15% of 927 | +68% |
| yes | 1226 | 1212 | -6% | -0% | 1120 | -9% | -1% | 844 | -5% | +0% | 5% of 1212 | +81379% |
