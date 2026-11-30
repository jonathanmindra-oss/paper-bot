# Coin tracker

Updated 2026-11-30 16:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1139 (each once, at first sight)
- Scam filter: 739 pass, 400 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 93 | 85 | -25% | -20% | 50 | -37% | -28% | 0 | - | - | 29% of 87 | +49% |
| jup_trend | 767 | 737 | -0% | -0% | 562 | -3% | -1% | 0 | - | - | 1% of 737 | +162157% |
| soltracker | 292 | 273 | -10% | -42% | 173 | -19% | -54% | 0 | - | - | 12% of 273 | +85% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1139 | 1082 | -5% | -1% | 776 | -9% | -2% | 0 | - | - | 6% of 1084 | +117460% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 400 | 388 | +2% | -0% | 276 | -4% | -1% | 0 | - | - | 9% of 388 | +330208% |
| pass | 739 | 694 | -8% | -1% | 500 | -11% | -3% | 0 | - | - | 4% of 696 | +23% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 352 | 327 | -15% | -43% | 204 | -24% | -55% | 0 | - | - | 12% of 328 | +79% |
| yes | 787 | 755 | +0% | -0% | 572 | -3% | -1% | 0 | - | - | 3% of 756 | +159323% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 372 | 345 | -13% | -38% | 214 | -23% | -52% | 0 | - | - | 16% of 347 | +79% |
| yes | 767 | 737 | -0% | -0% | 562 | -3% | -1% | 0 | - | - | 1% of 737 | +162157% |
