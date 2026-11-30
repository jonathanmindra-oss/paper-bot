# Coin tracker

Updated 2026-11-30 11:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 835 (each once, at first sight)
- Scam filter: 535 pass, 300 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 64 | 51 | -22% | -17% | 24 | -33% | -20% | 0 | - | - | 23% of 53 | +63% |
| jup_trend | 583 | 563 | -0% | -0% | 289 | -4% | -1% | 0 | - | - | 0% of 563 | +315326% |
| soltracker | 198 | 173 | -5% | -31% | 93 | +0% | -36% | 0 | - | - | 12% of 173 | +102% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 835 | 778 | -3% | -0% | 402 | -4% | -1% | 0 | - | - | 4% of 780 | +226716% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 300 | 276 | +3% | -0% | 158 | +3% | -1% | 0 | - | - | 8% of 276 | +576796% |
| pass | 535 | 502 | -6% | -1% | 244 | -8% | -2% | 0 | - | - | 2% of 504 | +25% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 238 | 205 | -11% | -35% | 107 | -7% | -46% | 0 | - | - | 13% of 206 | +96% |
| yes | 597 | 573 | +0% | -0% | 295 | -3% | -1% | 0 | - | - | 1% of 574 | +308914% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 252 | 215 | -9% | -26% | 113 | -5% | -33% | 0 | - | - | 15% of 217 | +96% |
| yes | 583 | 563 | -0% | -0% | 289 | -4% | -1% | 0 | - | - | 0% of 563 | +315326% |
