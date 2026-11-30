# Coin tracker

Updated 2026-11-30 15:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1107 (each once, at first sight)
- Scam filter: 715 pass, 392 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 90 | 81 | -23% | -19% | 49 | -38% | -30% | 0 | - | - | 29% of 83 | +49% |
| jup_trend | 751 | 727 | -0% | -0% | 534 | -3% | -1% | 0 | - | - | 1% of 727 | +170659% |
| soltracker | 279 | 258 | -8% | -40% | 163 | -17% | -54% | 0 | - | - | 12% of 258 | +89% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1107 | 1054 | -4% | -1% | 737 | -8% | -2% | 0 | - | - | 6% of 1056 | +123675% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 392 | 379 | +3% | -0% | 261 | -4% | -1% | 0 | - | - | 9% of 379 | +349185% |
| pass | 715 | 675 | -7% | -1% | 476 | -11% | -3% | 0 | - | - | 4% of 677 | +24% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 335 | 309 | -13% | -42% | 193 | -22% | -55% | 0 | - | - | 12% of 310 | +83% |
| yes | 772 | 745 | +0% | -0% | 544 | -3% | -1% | 0 | - | - | 3% of 746 | +167523% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 356 | 327 | -11% | -37% | 203 | -21% | -50% | 0 | - | - | 16% of 329 | +82% |
| yes | 751 | 727 | -0% | -0% | 534 | -3% | -1% | 0 | - | - | 1% of 727 | +170659% |
