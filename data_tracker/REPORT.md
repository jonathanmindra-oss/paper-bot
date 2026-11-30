# Coin tracker

Updated 2026-11-30 13:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 984 (each once, at first sight)
- Scam filter: 634 pass, 350 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 79 | 72 | -22% | -19% | 38 | -31% | -26% | 0 | - | - | 27% of 74 | +54% |
| jup_trend | 669 | 639 | -1% | -0% | 418 | -3% | -1% | 0 | - | - | 1% of 639 | +218016% |
| soltracker | 248 | 223 | -6% | -36% | 124 | -12% | -50% | 0 | - | - | 11% of 223 | +94% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 984 | 922 | -4% | -1% | 573 | -7% | -2% | 0 | - | - | 5% of 924 | +159065% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 350 | 333 | +3% | -0% | 213 | -1% | -1% | 0 | - | - | 8% of 333 | +427866% |
| pass | 634 | 589 | -7% | -1% | 360 | -10% | -3% | 0 | - | - | 3% of 591 | +24% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 299 | 270 | -12% | -39% | 146 | -18% | -52% | 0 | - | - | 12% of 271 | +88% |
| yes | 685 | 652 | -0% | -0% | 427 | -3% | -1% | 0 | - | - | 2% of 653 | +213422% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 315 | 283 | -9% | -34% | 155 | -16% | -47% | 0 | - | - | 15% of 285 | +86% |
| yes | 669 | 639 | -1% | -0% | 418 | -3% | -1% | 0 | - | - | 1% of 639 | +218016% |
