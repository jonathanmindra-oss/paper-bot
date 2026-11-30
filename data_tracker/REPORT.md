# Coin tracker

Updated 2026-11-30 16:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1156 (each once, at first sight)
- Scam filter: 753 pass, 403 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 94 | 87 | -25% | -20% | 51 | -38% | -30% | 0 | - | - | 29% of 89 | +52% |
| jup_trend | 771 | 739 | -1% | -0% | 566 | -3% | -1% | 0 | - | - | 1% of 739 | +161011% |
| soltracker | 305 | 279 | -10% | -42% | 185 | -21% | -55% | 0 | - | - | 11% of 279 | +83% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1156 | 1092 | -5% | -1% | 793 | -9% | -2% | 0 | - | - | 6% of 1094 | +114943% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 403 | 389 | +2% | -0% | 284 | -5% | -1% | 0 | - | - | 9% of 389 | +320907% |
| pass | 753 | 703 | -8% | -1% | 509 | -12% | -3% | 0 | - | - | 4% of 705 | +24% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 365 | 334 | -15% | -44% | 217 | -25% | -56% | 0 | - | - | 12% of 335 | +78% |
| yes | 791 | 758 | -0% | -0% | 576 | -3% | -1% | 0 | - | - | 3% of 759 | +158217% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 385 | 353 | -13% | -38% | 227 | -24% | -53% | 0 | - | - | 16% of 355 | +77% |
| yes | 771 | 739 | -1% | -0% | 566 | -3% | -1% | 0 | - | - | 1% of 739 | +161011% |
