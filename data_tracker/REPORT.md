# Coin tracker

Updated 2026-11-30 16:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1137 (each once, at first sight)
- Scam filter: 738 pass, 399 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 93 | 85 | -25% | -20% | 50 | -37% | -28% | 0 | - | - | 29% of 87 | +49% |
| jup_trend | 765 | 734 | -0% | -0% | 555 | -3% | -1% | 0 | - | - | 1% of 734 | +164202% |
| soltracker | 292 | 273 | -10% | -42% | 173 | -19% | -54% | 0 | - | - | 11% of 273 | +85% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1137 | 1079 | -5% | -1% | 769 | -9% | -2% | 0 | - | - | 6% of 1081 | +118529% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 399 | 386 | +2% | -0% | 273 | -4% | -1% | 0 | - | - | 9% of 386 | +333837% |
| pass | 738 | 693 | -8% | -1% | 496 | -11% | -3% | 0 | - | - | 4% of 695 | +23% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 352 | 327 | -15% | -43% | 203 | -24% | -55% | 0 | - | - | 12% of 328 | +79% |
| yes | 785 | 752 | +0% | -0% | 566 | -3% | -1% | 0 | - | - | 3% of 753 | +161012% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 372 | 345 | -13% | -38% | 214 | -23% | -52% | 0 | - | - | 16% of 347 | +79% |
| yes | 765 | 734 | -0% | -0% | 555 | -3% | -1% | 0 | - | - | 1% of 734 | +164202% |
