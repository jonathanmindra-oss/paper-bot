# Coin tracker

Updated 2026-11-30 15:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1094 (each once, at first sight)
- Scam filter: 705 pass, 389 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 89 | 80 | -23% | -19% | 48 | -37% | -28% | 0 | - | - | 29% of 82 | +49% |
| jup_trend | 739 | 709 | -0% | -0% | 523 | -3% | -1% | 0 | - | - | 1% of 709 | +174249% |
| soltracker | 279 | 258 | -8% | -40% | 163 | -17% | -54% | 0 | - | - | 12% of 258 | +89% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1094 | 1035 | -4% | -1% | 725 | -8% | -2% | 0 | - | - | 6% of 1037 | +125722% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 389 | 371 | +3% | -0% | 258 | -3% | -1% | 0 | - | - | 9% of 371 | +353245% |
| pass | 705 | 664 | -7% | -1% | 467 | -11% | -3% | 0 | - | - | 4% of 666 | +24% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 335 | 309 | -13% | -42% | 192 | -22% | -55% | 0 | - | - | 12% of 310 | +83% |
| yes | 759 | 726 | +0% | -0% | 533 | -3% | -1% | 0 | - | - | 3% of 727 | +170980% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 355 | 326 | -11% | -37% | 202 | -21% | -50% | 0 | - | - | 16% of 328 | +82% |
| yes | 739 | 709 | -0% | -0% | 523 | -3% | -1% | 0 | - | - | 1% of 709 | +174249% |
