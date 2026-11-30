# Coin tracker

Updated 2026-11-30 21:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1427 (each once, at first sight)
- Scam filter: 941 pass, 486 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 124 | 114 | -28% | -23% | 91 | -45% | -51% | 0 | - | - | 28% of 116 | +48% |
| jup_trend | 903 | 886 | -2% | -0% | 756 | -3% | -1% | 0 | - | - | 2% of 886 | +120551% |
| soltracker | 432 | 404 | -18% | -45% | 292 | -31% | -58% | 0 | - | - | 11% of 404 | +80% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1427 | 1381 | -9% | -1% | 1126 | -13% | -3% | 0 | - | - | 7% of 1383 | +80962% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 486 | 474 | -1% | -0% | 397 | -10% | -1% | 0 | - | - | 9% of 474 | +229581% |
| pass | 941 | 907 | -13% | -2% | 729 | -15% | -4% | 0 | - | - | 5% of 909 | +27% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 515 | 481 | -22% | -46% | 349 | -33% | -59% | 0 | - | - | 12% of 482 | +76% |
| yes | 912 | 900 | -2% | -0% | 777 | -4% | -1% | 0 | - | - | 4% of 901 | +117293% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 524 | 495 | -20% | -43% | 370 | -34% | -58% | 0 | - | - | 15% of 497 | +73% |
| yes | 903 | 886 | -2% | -0% | 756 | -3% | -1% | 0 | - | - | 2% of 886 | +120551% |
