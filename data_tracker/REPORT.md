# Coin tracker

Updated 2026-11-30 22:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1428 (each once, at first sight)
- Scam filter: 942 pass, 486 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 124 | 115 | -28% | -24% | 91 | -45% | -51% | 0 | - | - | 29% of 117 | +48% |
| jup_trend | 904 | 889 | -3% | -0% | 761 | -3% | -1% | 0 | - | - | 2% of 889 | +119759% |
| soltracker | 432 | 404 | -18% | -45% | 292 | -31% | -58% | 0 | - | - | 11% of 404 | +80% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1428 | 1385 | -9% | -1% | 1131 | -13% | -3% | 0 | - | - | 7% of 1387 | +80604% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 486 | 474 | -1% | -0% | 398 | -10% | -1% | 0 | - | - | 9% of 474 | +229004% |
| pass | 942 | 911 | -13% | -2% | 733 | -15% | -4% | 0 | - | - | 5% of 913 | +27% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 516 | 483 | -22% | -46% | 350 | -33% | -59% | 0 | - | - | 12% of 484 | +76% |
| yes | 912 | 902 | -2% | -0% | 781 | -4% | -1% | 0 | - | - | 4% of 903 | +116692% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 524 | 496 | -20% | -43% | 370 | -34% | -58% | 0 | - | - | 15% of 498 | +73% |
| yes | 904 | 889 | -3% | -0% | 761 | -3% | -1% | 0 | - | - | 2% of 889 | +119759% |
