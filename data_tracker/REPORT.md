# Coin tracker

Updated 2026-11-30 13:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 991 (each once, at first sight)
- Scam filter: 637 pass, 354 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 81 | 72 | -22% | -19% | 41 | -31% | -24% | 0 | - | - | 27% of 74 | +52% |
| jup_trend | 674 | 639 | -1% | -0% | 431 | -3% | -1% | 0 | - | - | 1% of 639 | +211440% |
| soltracker | 248 | 223 | -6% | -36% | 132 | -14% | -50% | 0 | - | - | 11% of 223 | +91% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 991 | 922 | -4% | -1% | 596 | -7% | -2% | 0 | - | - | 5% of 924 | +152927% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 354 | 333 | +3% | -0% | 221 | -2% | -1% | 0 | - | - | 8% of 333 | +412378% |
| pass | 637 | 589 | -7% | -1% | 375 | -10% | -3% | 0 | - | - | 3% of 591 | +24% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 300 | 270 | -12% | -39% | 154 | -19% | -52% | 0 | - | - | 12% of 271 | +86% |
| yes | 691 | 652 | -0% | -0% | 442 | -3% | -1% | 0 | - | - | 2% of 653 | +206179% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 317 | 283 | -9% | -34% | 165 | -18% | -47% | 0 | - | - | 15% of 285 | +83% |
| yes | 674 | 639 | -1% | -0% | 431 | -3% | -1% | 0 | - | - | 1% of 639 | +211440% |
