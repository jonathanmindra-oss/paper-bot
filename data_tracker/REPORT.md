# Coin tracker

Updated 2026-11-30 11:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 835 (each once, at first sight)
- Scam filter: 535 pass, 300 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 64 | 51 | -22% | -17% | 25 | -35% | -24% | 0 | - | - | 25% of 53 | +63% |
| jup_trend | 583 | 564 | -0% | -0% | 309 | -3% | -1% | 0 | - | - | 0% of 564 | +294918% |
| soltracker | 198 | 185 | -7% | -33% | 93 | +0% | -36% | 0 | - | - | 11% of 185 | +102% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 835 | 791 | -3% | -0% | 423 | -4% | -1% | 0 | - | - | 4% of 793 | +215462% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 300 | 282 | +1% | -0% | 163 | +3% | -1% | 0 | - | - | 8% of 282 | +559103% |
| pass | 535 | 509 | -6% | -1% | 260 | -8% | -2% | 0 | - | - | 3% of 511 | +26% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 238 | 217 | -13% | -37% | 108 | -7% | -46% | 0 | - | - | 12% of 218 | +96% |
| yes | 597 | 574 | +0% | -0% | 315 | -2% | -1% | 0 | - | - | 1% of 575 | +289302% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 252 | 227 | -10% | -30% | 114 | -6% | -34% | 0 | - | - | 14% of 229 | +96% |
| yes | 583 | 564 | -0% | -0% | 309 | -3% | -1% | 0 | - | - | 0% of 564 | +294918% |
