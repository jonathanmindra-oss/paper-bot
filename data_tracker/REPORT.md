# Coin tracker

Updated 2026-11-30 10:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 774 (each once, at first sight)
- Scam filter: 500 pass, 274 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 52 | 47 | -19% | -14% | 14 | -25% | -15% | 0 | - | - | 20% of 49 | +47% |
| jup_trend | 558 | 516 | -0% | -0% | 178 | -3% | -1% | 0 | - | - | 0% of 516 | +5% |
| soltracker | 173 | 153 | -3% | -30% | 67 | +7% | -22% | 0 | - | - | 12% of 153 | +89% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 774 | 707 | -2% | -0% | 255 | -1% | -1% | 0 | - | - | 4% of 709 | +29% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 274 | 254 | +5% | -0% | 110 | +12% | -0% | 0 | - | - | 7% of 254 | +46% |
| pass | 500 | 453 | -6% | -1% | 145 | -11% | -2% | 0 | - | - | 3% of 455 | +17% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 204 | 182 | -10% | -34% | 75 | +0% | -24% | 0 | - | - | 13% of 183 | +83% |
| yes | 570 | 525 | +1% | -0% | 180 | -1% | -1% | 0 | - | - | 1% of 526 | +7% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 216 | 191 | -6% | -23% | 77 | +4% | -17% | 0 | - | - | 14% of 193 | +84% |
| yes | 558 | 516 | -0% | -0% | 178 | -3% | -1% | 0 | - | - | 0% of 516 | +5% |
