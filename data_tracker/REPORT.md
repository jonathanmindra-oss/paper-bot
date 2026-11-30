# Coin tracker

Updated 2026-11-30 16:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1154 (each once, at first sight)
- Scam filter: 752 pass, 402 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 94 | 86 | -24% | -19% | 51 | -38% | -30% | 0 | - | - | 28% of 88 | +52% |
| jup_trend | 769 | 738 | -1% | -0% | 564 | -3% | -1% | 0 | - | - | 1% of 738 | +161582% |
| soltracker | 305 | 279 | -10% | -42% | 185 | -21% | -55% | 0 | - | - | 11% of 279 | +83% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1154 | 1090 | -5% | -1% | 791 | -9% | -2% | 0 | - | - | 6% of 1092 | +115234% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 402 | 389 | +2% | -0% | 282 | -5% | -1% | 0 | - | - | 9% of 389 | +323182% |
| pass | 752 | 701 | -8% | -1% | 509 | -12% | -3% | 0 | - | - | 4% of 703 | +24% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 365 | 333 | -15% | -43% | 217 | -25% | -56% | 0 | - | - | 12% of 334 | +78% |
| yes | 789 | 757 | -0% | -0% | 574 | -3% | -1% | 0 | - | - | 3% of 758 | +158768% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 385 | 352 | -13% | -38% | 227 | -24% | -53% | 0 | - | - | 16% of 354 | +77% |
| yes | 769 | 738 | -1% | -0% | 564 | -3% | -1% | 0 | - | - | 1% of 738 | +161582% |
