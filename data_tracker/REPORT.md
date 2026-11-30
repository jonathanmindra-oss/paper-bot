# Coin tracker

Updated 2026-11-30 17:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1188 (each once, at first sight)
- Scam filter: 777 pass, 411 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 95 | 91 | -26% | -20% | 59 | -40% | -31% | 0 | - | - | 29% of 93 | +48% |
| jup_trend | 782 | 767 | -1% | -0% | 576 | -4% | -1% | 0 | - | - | 1% of 767 | +158216% |
| soltracker | 326 | 292 | -11% | -43% | 198 | -24% | -58% | 0 | - | - | 11% of 292 | +88% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1188 | 1137 | -5% | -1% | 823 | -11% | -2% | 0 | - | - | 6% of 1139 | +110756% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 411 | 400 | +2% | -0% | 297 | -8% | -1% | 0 | - | - | 9% of 400 | +306867% |
| pass | 777 | 737 | -9% | -1% | 526 | -12% | -3% | 0 | - | - | 4% of 739 | +24% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 386 | 351 | -16% | -44% | 233 | -28% | -58% | 0 | - | - | 12% of 352 | +82% |
| yes | 802 | 786 | -0% | -0% | 590 | -4% | -1% | 0 | - | - | 3% of 787 | +154463% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 406 | 370 | -14% | -39% | 247 | -27% | -55% | 0 | - | - | 16% of 372 | +80% |
| yes | 782 | 767 | -1% | -0% | 576 | -4% | -1% | 0 | - | - | 1% of 767 | +158216% |
