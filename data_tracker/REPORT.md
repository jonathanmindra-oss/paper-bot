# Coin tracker

Updated 2026-11-30 20:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1382 (each once, at first sight)
- Scam filter: 908 pass, 474 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 115 | 107 | -28% | -21% | 81 | -44% | -50% | 0 | - | - | 29% of 109 | +51% |
| jup_trend | 886 | 857 | -2% | -0% | 728 | -3% | -1% | 0 | - | - | 2% of 857 | +125185% |
| soltracker | 404 | 382 | -17% | -45% | 273 | -30% | -58% | 0 | - | - | 10% of 382 | +82% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1382 | 1324 | -8% | -1% | 1070 | -13% | -3% | 0 | - | - | 6% of 1326 | +85197% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 474 | 457 | -0% | -0% | 384 | -10% | -1% | 0 | - | - | 9% of 457 | +237352% |
| pass | 908 | 867 | -13% | -2% | 686 | -14% | -4% | 0 | - | - | 5% of 869 | +25% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 481 | 451 | -21% | -46% | 324 | -33% | -58% | 0 | - | - | 12% of 452 | +75% |
| yes | 901 | 873 | -2% | -0% | 746 | -4% | -1% | 0 | - | - | 4% of 874 | +122167% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 496 | 467 | -19% | -42% | 342 | -33% | -57% | 0 | - | - | 15% of 469 | +76% |
| yes | 886 | 857 | -2% | -0% | 728 | -3% | -1% | 0 | - | - | 2% of 857 | +125185% |
