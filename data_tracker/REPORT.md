# Coin tracker

Updated 2026-11-30 10:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 780 (each once, at first sight)
- Scam filter: 504 pass, 276 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 53 | 48 | -21% | -16% | 16 | -29% | -20% | 0 | - | - | 22% of 50 | +42% |
| jup_trend | 563 | 516 | -0% | -0% | 207 | -3% | -1% | 0 | - | - | 0% of 516 | +7% |
| soltracker | 173 | 153 | -3% | -30% | 67 | +7% | -22% | 0 | - | - | 12% of 153 | +89% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 780 | 708 | -2% | -0% | 286 | -2% | -1% | 0 | - | - | 4% of 710 | +28% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 276 | 255 | +4% | -0% | 122 | +10% | -0% | 0 | - | - | 7% of 255 | +41% |
| pass | 504 | 453 | -6% | -1% | 164 | -10% | -2% | 0 | - | - | 3% of 455 | +18% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 206 | 182 | -10% | -34% | 76 | -1% | -27% | 0 | - | - | 13% of 183 | +88% |
| yes | 574 | 526 | +1% | -0% | 210 | -2% | -1% | 0 | - | - | 1% of 527 | +6% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 217 | 192 | -7% | -23% | 79 | +3% | -22% | 0 | - | - | 14% of 194 | +82% |
| yes | 563 | 516 | -0% | -0% | 207 | -3% | -1% | 0 | - | - | 0% of 516 | +7% |
