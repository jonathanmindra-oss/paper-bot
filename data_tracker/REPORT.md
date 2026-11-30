# Coin tracker

Updated 2026-11-30 11:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 853 (each once, at first sight)
- Scam filter: 545 pass, 308 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 65 | 54 | -24% | -18% | 28 | -32% | -22% | 0 | - | - | 29% of 56 | +63% |
| jup_trend | 591 | 569 | -0% | -0% | 323 | -3% | -1% | 0 | - | - | 0% of 569 | +282135% |
| soltracker | 207 | 185 | -7% | -33% | 99 | -3% | -46% | 0 | - | - | 11% of 185 | +99% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 853 | 799 | -4% | -0% | 446 | -4% | -1% | 0 | - | - | 5% of 801 | +204352% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 308 | 286 | +1% | -0% | 170 | +2% | -1% | 0 | - | - | 8% of 286 | +536083% |
| pass | 545 | 513 | -6% | -1% | 276 | -8% | -2% | 0 | - | - | 3% of 515 | +26% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 247 | 217 | -13% | -37% | 115 | -9% | -49% | 0 | - | - | 12% of 218 | +93% |
| yes | 606 | 582 | -0% | -0% | 331 | -2% | -1% | 0 | - | - | 2% of 583 | +275318% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 262 | 230 | -11% | -31% | 123 | -8% | -36% | 0 | - | - | 16% of 232 | +93% |
| yes | 591 | 569 | -0% | -0% | 323 | -3% | -1% | 0 | - | - | 0% of 569 | +282135% |
