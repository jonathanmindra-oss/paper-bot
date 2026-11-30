# Coin tracker

Updated 2026-11-30 10:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 802 (each once, at first sight)
- Scam filter: 516 pass, 286 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 56 | 50 | -21% | -16% | 20 | -31% | -20% | 0 | - | - | 23% of 52 | +41% |
| jup_trend | 570 | 543 | -0% | -0% | 265 | -3% | -1% | 0 | - | - | 0% of 543 | +8% |
| soltracker | 185 | 163 | -3% | -30% | 82 | -5% | -30% | 0 | - | - | 12% of 163 | +88% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 802 | 747 | -2% | -0% | 363 | -5% | -1% | 0 | - | - | 4% of 749 | +27% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 286 | 264 | +4% | -0% | 146 | +5% | -1% | 0 | - | - | 8% of 264 | +41% |
| pass | 516 | 483 | -5% | -1% | 217 | -12% | -2% | 0 | - | - | 2% of 485 | +18% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 218 | 193 | -9% | -36% | 94 | -11% | -41% | 0 | - | - | 13% of 194 | +86% |
| yes | 584 | 554 | +0% | -0% | 269 | -3% | -1% | 0 | - | - | 1% of 555 | +7% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 232 | 204 | -7% | -25% | 98 | -9% | -30% | 0 | - | - | 15% of 206 | +81% |
| yes | 570 | 543 | -0% | -0% | 265 | -3% | -1% | 0 | - | - | 0% of 543 | +8% |
