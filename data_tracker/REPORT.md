# Coin tracker

Updated 2026-11-30 10:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 801 (each once, at first sight)
- Scam filter: 515 pass, 286 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 56 | 48 | -21% | -16% | 18 | -31% | -20% | 0 | - | - | 22% of 50 | +38% |
| jup_trend | 569 | 529 | -0% | -0% | 238 | -3% | -1% | 0 | - | - | 0% of 529 | +8% |
| soltracker | 185 | 163 | -3% | -30% | 82 | -5% | -30% | 0 | - | - | 12% of 163 | +88% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 801 | 731 | -2% | -0% | 334 | -5% | -1% | 0 | - | - | 4% of 733 | +29% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 286 | 260 | +4% | -0% | 137 | +6% | -1% | 0 | - | - | 7% of 260 | +43% |
| pass | 515 | 471 | -5% | -1% | 197 | -12% | -2% | 0 | - | - | 3% of 473 | +19% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 218 | 192 | -9% | -35% | 92 | -11% | -41% | 0 | - | - | 13% of 193 | +86% |
| yes | 583 | 539 | +1% | -0% | 242 | -2% | -1% | 0 | - | - | 1% of 540 | +7% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 232 | 202 | -7% | -25% | 96 | -8% | -30% | 0 | - | - | 14% of 204 | +81% |
| yes | 569 | 529 | -0% | -0% | 238 | -3% | -1% | 0 | - | - | 0% of 529 | +8% |
