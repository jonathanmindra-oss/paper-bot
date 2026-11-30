# Coin tracker

Updated 2026-11-30 14:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1005 (each once, at first sight)
- Scam filter: 646 pass, 359 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 82 | 73 | -22% | -19% | 42 | -32% | -26% | 0 | - | - | 28% of 75 | +51% |
| jup_trend | 687 | 644 | -1% | -0% | 442 | -3% | -1% | 0 | - | - | 1% of 644 | +206178% |
| soltracker | 248 | 223 | -6% | -36% | 132 | -14% | -50% | 0 | - | - | 11% of 223 | +91% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1005 | 928 | -4% | -1% | 608 | -7% | -2% | 0 | - | - | 5% of 930 | +149909% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 359 | 334 | +3% | -0% | 222 | -2% | -1% | 0 | - | - | 8% of 334 | +410521% |
| pass | 646 | 594 | -7% | -1% | 386 | -10% | -3% | 0 | - | - | 4% of 596 | +23% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 300 | 270 | -12% | -39% | 155 | -20% | -53% | 0 | - | - | 12% of 271 | +85% |
| yes | 705 | 658 | -0% | -0% | 453 | -3% | -1% | 0 | - | - | 3% of 659 | +201173% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 318 | 284 | -9% | -34% | 166 | -18% | -48% | 0 | - | - | 15% of 286 | +83% |
| yes | 687 | 644 | -1% | -0% | 442 | -3% | -1% | 0 | - | - | 1% of 644 | +206178% |
