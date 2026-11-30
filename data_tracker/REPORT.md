# Coin tracker

Updated 2026-11-30 16:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1157 (each once, at first sight)
- Scam filter: 754 pass, 403 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 94 | 88 | -25% | -20% | 52 | -37% | -28% | 0 | - | - | 30% of 90 | +51% |
| jup_trend | 772 | 747 | -1% | -0% | 569 | -3% | -1% | 0 | - | - | 1% of 747 | +160162% |
| soltracker | 305 | 279 | -10% | -42% | 185 | -21% | -55% | 0 | - | - | 11% of 279 | +83% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1157 | 1101 | -5% | -1% | 797 | -9% | -2% | 0 | - | - | 6% of 1103 | +114366% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 403 | 391 | +2% | -0% | 285 | -5% | -1% | 0 | - | - | 9% of 391 | +319781% |
| pass | 754 | 710 | -8% | -1% | 512 | -12% | -3% | 0 | - | - | 4% of 712 | +24% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 365 | 334 | -15% | -44% | 217 | -25% | -56% | 0 | - | - | 13% of 335 | +78% |
| yes | 792 | 767 | -0% | -0% | 580 | -3% | -1% | 0 | - | - | 3% of 768 | +157126% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 385 | 354 | -14% | -39% | 228 | -24% | -53% | 0 | - | - | 16% of 356 | +77% |
| yes | 772 | 747 | -1% | -0% | 569 | -3% | -1% | 0 | - | - | 1% of 747 | +160162% |
