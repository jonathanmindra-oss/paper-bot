# Coin tracker

Updated 2026-12-01 18:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2145 (each once, at first sight)
- Scam filter: 1462 pass, 683 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 238 | 227 | -23% | -25% | 195 | -47% | -57% | 100 | -51% | -68% | 30% of 229 | +55% |
| jup_trend | 1216 | 1194 | -6% | -0% | 1099 | -9% | -1% | 808 | -4% | +0% | 5% of 1194 | +82934% |
| soltracker | 750 | 729 | -22% | -47% | 644 | -36% | -59% | 347 | -34% | -61% | 12% of 729 | +72% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2145 | 2093 | -13% | -2% | 1897 | -21% | -7% | 1237 | -16% | -6% | 10% of 2095 | +48076% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 683 | 670 | -5% | -0% | 628 | -15% | -1% | 431 | -11% | -1% | 12% of 670 | +145151% |
| pass | 1462 | 1423 | -16% | -4% | 1269 | -23% | -12% | 806 | -18% | -11% | 8% of 1425 | +35% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 927 | 898 | -25% | -48% | 792 | -39% | -61% | 413 | -37% | -63% | 14% of 899 | +71% |
| yes | 1218 | 1195 | -4% | -0% | 1105 | -8% | -1% | 824 | -5% | +0% | 6% of 1196 | +82483% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 929 | 899 | -22% | -43% | 798 | -37% | -59% | 429 | -37% | -62% | 16% of 901 | +69% |
| yes | 1216 | 1194 | -6% | -0% | 1099 | -9% | -1% | 808 | -4% | +0% | 5% of 1194 | +82934% |
