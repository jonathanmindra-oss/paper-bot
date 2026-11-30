# Coin tracker

Updated 2026-11-30 14:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1074 (each once, at first sight)
- Scam filter: 689 pass, 385 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 84 | 79 | -22% | -19% | 43 | -33% | -27% | 0 | - | - | 27% of 81 | +52% |
| jup_trend | 729 | 674 | -1% | -0% | 499 | -3% | -1% | 0 | - | - | 1% of 674 | +182629% |
| soltracker | 273 | 248 | -7% | -40% | 153 | -19% | -54% | 0 | - | - | 11% of 248 | +88% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1074 | 989 | -4% | -1% | 687 | -8% | -2% | 0 | - | - | 5% of 991 | +132674% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 385 | 354 | +3% | -0% | 245 | -4% | -1% | 0 | - | - | 9% of 354 | +371987% |
| pass | 689 | 635 | -8% | -1% | 442 | -11% | -3% | 0 | - | - | 4% of 637 | +23% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 326 | 299 | -13% | -40% | 179 | -24% | -55% | 0 | - | - | 12% of 300 | +83% |
| yes | 748 | 690 | -0% | -0% | 508 | -3% | -1% | 0 | - | - | 3% of 691 | +179394% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 345 | 315 | -10% | -36% | 188 | -23% | -50% | 0 | - | - | 15% of 317 | +81% |
| yes | 729 | 674 | -1% | -0% | 499 | -3% | -1% | 0 | - | - | 1% of 674 | +182629% |
