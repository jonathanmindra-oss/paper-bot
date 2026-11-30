# Coin tracker

Updated 2026-11-30 17:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1192 (each once, at first sight)
- Scam filter: 780 pass, 412 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 96 | 92 | -26% | -21% | 62 | -41% | -35% | 0 | - | - | 29% of 94 | +46% |
| jup_trend | 785 | 769 | -1% | -0% | 583 | -4% | -1% | 0 | - | - | 1% of 769 | +156316% |
| soltracker | 326 | 305 | -13% | -45% | 198 | -24% | -58% | 0 | - | - | 11% of 305 | +88% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1192 | 1152 | -6% | -1% | 833 | -11% | -2% | 0 | - | - | 6% of 1154 | +109426% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 412 | 402 | +2% | -0% | 300 | -8% | -1% | 0 | - | - | 9% of 402 | +303799% |
| pass | 780 | 750 | -10% | -1% | 533 | -13% | -3% | 0 | - | - | 4% of 752 | +23% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 388 | 364 | -17% | -46% | 237 | -28% | -58% | 0 | - | - | 12% of 365 | +81% |
| yes | 804 | 788 | -0% | -0% | 596 | -4% | -1% | 0 | - | - | 3% of 789 | +152908% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 407 | 383 | -16% | -42% | 250 | -28% | -55% | 0 | - | - | 16% of 385 | +79% |
| yes | 785 | 769 | -1% | -0% | 583 | -4% | -1% | 0 | - | - | 1% of 769 | +156316% |
