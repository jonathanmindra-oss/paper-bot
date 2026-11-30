# Coin tracker

Updated 2026-11-30 11:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 865 (each once, at first sight)
- Scam filter: 553 pass, 312 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 66 | 54 | -24% | -18% | 28 | -32% | -22% | 0 | - | - | 29% of 56 | +63% |
| jup_trend | 603 | 571 | -0% | -0% | 339 | -3% | -1% | 0 | - | - | 0% of 571 | +268820% |
| soltracker | 207 | 185 | -7% | -33% | 99 | -3% | -46% | 0 | - | - | 11% of 185 | +99% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 865 | 801 | -4% | -0% | 462 | -4% | -1% | 0 | - | - | 5% of 803 | +197275% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 312 | 287 | +1% | -0% | 172 | +2% | -1% | 0 | - | - | 8% of 287 | +529849% |
| pass | 553 | 514 | -6% | -1% | 290 | -8% | -2% | 0 | - | - | 3% of 516 | +25% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 247 | 217 | -13% | -37% | 116 | -10% | -49% | 0 | - | - | 12% of 218 | +93% |
| yes | 618 | 584 | -0% | -0% | 346 | -3% | -1% | 0 | - | - | 2% of 585 | +263383% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 262 | 230 | -11% | -31% | 123 | -8% | -36% | 0 | - | - | 16% of 232 | +93% |
| yes | 603 | 571 | -0% | -0% | 339 | -3% | -1% | 0 | - | - | 0% of 571 | +268820% |
