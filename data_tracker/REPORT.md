# Coin tracker

Updated 2026-11-30 19:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1326 (each once, at first sight)
- Scam filter: 869 pass, 457 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 109 | 102 | -27% | -20% | 76 | -43% | -44% | 0 | - | - | 30% of 104 | +53% |
| jup_trend | 857 | 814 | -2% | -0% | 663 | -4% | -1% | 0 | - | - | 2% of 814 | +137456% |
| soltracker | 382 | 356 | -17% | -48% | 248 | -28% | -58% | 0 | - | - | 11% of 356 | +86% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1326 | 1254 | -8% | -1% | 975 | -13% | -3% | 0 | - | - | 6% of 1256 | +93495% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 457 | 438 | +1% | -0% | 348 | -10% | -1% | 0 | - | - | 9% of 438 | +261904% |
| pass | 869 | 816 | -12% | -2% | 627 | -15% | -4% | 0 | - | - | 5% of 818 | +25% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 452 | 422 | -20% | -48% | 297 | -32% | -59% | 0 | - | - | 12% of 423 | +78% |
| yes | 874 | 832 | -1% | -0% | 678 | -5% | -1% | 0 | - | - | 4% of 833 | +134417% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 469 | 440 | -18% | -43% | 312 | -32% | -58% | 0 | - | - | 15% of 442 | +79% |
| yes | 857 | 814 | -2% | -0% | 663 | -4% | -1% | 0 | - | - | 2% of 814 | +137456% |
