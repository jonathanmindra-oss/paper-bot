# Coin tracker

Updated 2026-11-30 15:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1084 (each once, at first sight)
- Scam filter: 696 pass, 388 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 87 | 80 | -23% | -19% | 48 | -37% | -28% | 0 | - | - | 29% of 82 | +49% |
| jup_trend | 737 | 705 | -0% | -0% | 516 | -3% | -1% | 0 | - | - | 1% of 705 | +176612% |
| soltracker | 273 | 258 | -8% | -40% | 153 | -19% | -54% | 0 | - | - | 12% of 258 | +88% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1084 | 1031 | -4% | -1% | 708 | -9% | -2% | 0 | - | - | 6% of 1033 | +128739% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 388 | 369 | +3% | -0% | 255 | -4% | -1% | 0 | - | - | 9% of 369 | +357400% |
| pass | 696 | 662 | -8% | -1% | 453 | -11% | -3% | 0 | - | - | 4% of 664 | +23% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 328 | 309 | -13% | -42% | 182 | -25% | -55% | 0 | - | - | 12% of 310 | +82% |
| yes | 756 | 722 | +0% | -0% | 526 | -3% | -1% | 0 | - | - | 3% of 723 | +173256% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 347 | 326 | -11% | -37% | 192 | -23% | -50% | 0 | - | - | 16% of 328 | +80% |
| yes | 737 | 705 | -0% | -0% | 516 | -3% | -1% | 0 | - | - | 1% of 705 | +176612% |
