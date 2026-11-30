# Coin tracker

Updated 2026-11-30 13:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 956 (each once, at first sight)
- Scam filter: 615 pass, 341 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 78 | 72 | -22% | -19% | 38 | -31% | -26% | 0 | - | - | 27% of 74 | +54% |
| jup_trend | 658 | 633 | -1% | -0% | 407 | -3% | -1% | 0 | - | - | 1% of 633 | +223908% |
| soltracker | 232 | 213 | -4% | -36% | 124 | -12% | -50% | 0 | - | - | 12% of 213 | +94% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 956 | 906 | -3% | -1% | 562 | -7% | -2% | 0 | - | - | 5% of 908 | +162178% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 341 | 327 | +3% | -0% | 208 | -2% | -1% | 0 | - | - | 9% of 327 | +438151% |
| pass | 615 | 579 | -7% | -1% | 354 | -10% | -3% | 0 | - | - | 3% of 581 | +24% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 282 | 259 | -11% | -40% | 146 | -18% | -52% | 0 | - | - | 12% of 260 | +88% |
| yes | 674 | 647 | +0% | -0% | 416 | -3% | -1% | 0 | - | - | 2% of 648 | +219065% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 298 | 273 | -8% | -33% | 155 | -16% | -47% | 0 | - | - | 16% of 275 | +86% |
| yes | 658 | 633 | -1% | -0% | 407 | -3% | -1% | 0 | - | - | 1% of 633 | +223908% |
