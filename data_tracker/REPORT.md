# Coin tracker

Updated 2026-11-30 20:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1383 (each once, at first sight)
- Scam filter: 909 pass, 474 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 116 | 108 | -29% | -21% | 81 | -44% | -50% | 0 | - | - | 29% of 110 | +51% |
| jup_trend | 886 | 859 | -3% | -0% | 728 | -3% | -1% | 0 | - | - | 2% of 859 | +125185% |
| soltracker | 404 | 382 | -17% | -45% | 273 | -30% | -58% | 0 | - | - | 10% of 382 | +82% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1383 | 1327 | -8% | -1% | 1070 | -13% | -3% | 0 | - | - | 6% of 1329 | +85197% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 474 | 458 | -0% | -0% | 384 | -10% | -1% | 0 | - | - | 9% of 458 | +237352% |
| pass | 909 | 869 | -13% | -2% | 686 | -14% | -4% | 0 | - | - | 5% of 871 | +25% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 482 | 452 | -21% | -46% | 324 | -33% | -58% | 0 | - | - | 11% of 453 | +75% |
| yes | 901 | 875 | -2% | -0% | 746 | -4% | -1% | 0 | - | - | 4% of 876 | +122167% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 497 | 468 | -19% | -43% | 342 | -33% | -57% | 0 | - | - | 15% of 470 | +76% |
| yes | 886 | 859 | -3% | -0% | 728 | -3% | -1% | 0 | - | - | 2% of 859 | +125185% |
