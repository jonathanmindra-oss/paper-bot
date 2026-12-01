# Coin tracker

Updated 2026-12-01 19:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2181 (each once, at first sight)
- Scam filter: 1490 pass, 691 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 248 | 236 | -21% | -24% | 203 | -47% | -57% | 107 | -52% | -68% | 29% of 238 | +55% |
| jup_trend | 1228 | 1216 | -6% | -0% | 1125 | -9% | -1% | 851 | -5% | +0% | 5% of 1216 | +81018% |
| soltracker | 764 | 750 | -20% | -46% | 657 | -36% | -59% | 367 | -36% | -61% | 12% of 750 | +72% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2181 | 2143 | -12% | -2% | 1938 | -21% | -7% | 1304 | -16% | -6% | 9% of 2145 | +47059% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 691 | 683 | -5% | -0% | 634 | -15% | -1% | 450 | -12% | -1% | 12% of 683 | +143777% |
| pass | 1490 | 1460 | -15% | -5% | 1304 | -24% | -12% | 854 | -19% | -12% | 8% of 1462 | +35% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 952 | 926 | -23% | -47% | 809 | -39% | -61% | 436 | -38% | -63% | 13% of 927 | +70% |
| yes | 1229 | 1217 | -4% | -0% | 1129 | -8% | -1% | 868 | -5% | +0% | 6% of 1218 | +80729% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 953 | 927 | -20% | -42% | 813 | -38% | -59% | 453 | -38% | -62% | 15% of 929 | +68% |
| yes | 1228 | 1216 | -6% | -0% | 1125 | -9% | -1% | 851 | -5% | +0% | 5% of 1216 | +81018% |
