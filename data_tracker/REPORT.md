# Coin tracker

Updated 2026-11-30 11:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 821 (each once, at first sight)
- Scam filter: 525 pass, 296 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 58 | 50 | -21% | -16% | 23 | -35% | -24% | 0 | - | - | 23% of 52 | +64% |
| jup_trend | 574 | 558 | -0% | -0% | 281 | -4% | -1% | 0 | - | - | 0% of 558 | +8% |
| soltracker | 198 | 173 | -5% | -31% | 93 | +0% | -36% | 0 | - | - | 12% of 173 | +102% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 821 | 772 | -3% | -0% | 393 | -4% | -1% | 0 | - | - | 4% of 774 | +33% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 296 | 274 | +3% | -0% | 155 | +3% | -1% | 0 | - | - | 8% of 274 | +44% |
| pass | 525 | 498 | -6% | -1% | 238 | -9% | -2% | 0 | - | - | 2% of 500 | +26% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 232 | 203 | -11% | -35% | 107 | -7% | -46% | 0 | - | - | 13% of 204 | +96% |
| yes | 589 | 569 | +0% | -0% | 286 | -3% | -1% | 0 | - | - | 1% of 570 | +9% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 247 | 214 | -9% | -28% | 112 | -5% | -34% | 0 | - | - | 15% of 216 | +96% |
| yes | 574 | 558 | -0% | -0% | 281 | -4% | -1% | 0 | - | - | 0% of 558 | +8% |
