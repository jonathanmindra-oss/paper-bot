# Coin tracker

Updated 2026-11-30 21:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1425 (each once, at first sight)
- Scam filter: 940 pass, 485 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 123 | 113 | -29% | -24% | 90 | -46% | -53% | 0 | - | - | 29% of 115 | +48% |
| jup_trend | 902 | 886 | -2% | -0% | 752 | -3% | -1% | 0 | - | - | 2% of 886 | +121192% |
| soltracker | 432 | 404 | -18% | -45% | 279 | -30% | -58% | 0 | - | - | 11% of 404 | +80% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1425 | 1380 | -9% | -1% | 1108 | -13% | -3% | 0 | - | - | 7% of 1382 | +82277% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 485 | 474 | -1% | -0% | 392 | -10% | -1% | 0 | - | - | 9% of 474 | +232508% |
| pass | 940 | 906 | -13% | -2% | 716 | -14% | -4% | 0 | - | - | 5% of 908 | +27% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 515 | 480 | -22% | -46% | 335 | -33% | -58% | 0 | - | - | 12% of 481 | +77% |
| yes | 910 | 900 | -2% | -0% | 773 | -4% | -1% | 0 | - | - | 4% of 901 | +117900% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 523 | 494 | -20% | -43% | 356 | -34% | -58% | 0 | - | - | 15% of 496 | +73% |
| yes | 902 | 886 | -2% | -0% | 752 | -3% | -1% | 0 | - | - | 2% of 886 | +121192% |
