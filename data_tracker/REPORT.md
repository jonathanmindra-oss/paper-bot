# Coin tracker

Updated 2026-11-30 13:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 977 (each once, at first sight)
- Scam filter: 629 pass, 348 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 78 | 72 | -22% | -19% | 38 | -31% | -26% | 0 | - | - | 27% of 74 | +54% |
| jup_trend | 663 | 637 | -1% | -0% | 412 | -3% | -1% | 0 | - | - | 1% of 637 | +221191% |
| soltracker | 248 | 223 | -6% | -36% | 124 | -12% | -50% | 0 | - | - | 11% of 223 | +94% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 977 | 920 | -4% | -1% | 567 | -7% | -2% | 0 | - | - | 5% of 922 | +160748% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 348 | 332 | +3% | -0% | 211 | -1% | -1% | 0 | - | - | 8% of 332 | +431922% |
| pass | 629 | 588 | -7% | -1% | 356 | -10% | -3% | 0 | - | - | 3% of 590 | +24% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 298 | 269 | -12% | -40% | 146 | -18% | -52% | 0 | - | - | 12% of 270 | +88% |
| yes | 679 | 651 | -0% | -0% | 421 | -3% | -1% | 0 | - | - | 2% of 652 | +216463% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 314 | 283 | -9% | -34% | 155 | -16% | -47% | 0 | - | - | 15% of 285 | +86% |
| yes | 663 | 637 | -1% | -0% | 412 | -3% | -1% | 0 | - | - | 1% of 637 | +221191% |
