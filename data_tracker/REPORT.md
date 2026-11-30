# Coin tracker

Updated 2026-11-30 22:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1467 (each once, at first sight)
- Scam filter: 971 pass, 496 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 131 | 122 | -27% | -25% | 93 | -45% | -51% | 0 | - | - | 28% of 124 | +48% |
| jup_trend | 917 | 903 | -3% | -0% | 777 | -3% | -1% | 0 | - | - | 2% of 903 | +117293% |
| soltracker | 454 | 432 | -19% | -43% | 305 | -32% | -59% | 0 | - | - | 11% of 432 | +78% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1467 | 1425 | -9% | -1% | 1160 | -14% | -3% | 0 | - | - | 7% of 1427 | +78590% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 496 | 486 | -1% | -0% | 405 | -10% | -1% | 0 | - | - | 10% of 486 | +225047% |
| pass | 971 | 939 | -13% | -2% | 755 | -16% | -5% | 0 | - | - | 6% of 941 | +27% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 543 | 514 | -22% | -45% | 364 | -34% | -60% | 0 | - | - | 12% of 515 | +75% |
| yes | 924 | 911 | -2% | -0% | 796 | -5% | -1% | 0 | - | - | 4% of 912 | +114494% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 550 | 522 | -20% | -40% | 383 | -35% | -59% | 0 | - | - | 15% of 524 | +72% |
| yes | 917 | 903 | -3% | -0% | 777 | -3% | -1% | 0 | - | - | 2% of 903 | +117293% |
