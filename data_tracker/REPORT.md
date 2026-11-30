# Coin tracker

Updated 2026-11-30 19:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1306 (each once, at first sight)
- Scam filter: 856 pass, 450 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 109 | 102 | -27% | -20% | 76 | -43% | -44% | 0 | - | - | 29% of 104 | +53% |
| jup_trend | 851 | 812 | -2% | -0% | 658 | -4% | -1% | 0 | - | - | 2% of 812 | +138500% |
| soltracker | 367 | 356 | -17% | -48% | 232 | -27% | -58% | 0 | - | - | 11% of 356 | +86% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1306 | 1252 | -8% | -1% | 954 | -13% | -3% | 0 | - | - | 6% of 1254 | +95552% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 450 | 437 | +1% | -0% | 341 | -10% | -1% | 0 | - | - | 9% of 437 | +267278% |
| pass | 856 | 815 | -12% | -2% | 613 | -14% | -4% | 0 | - | - | 5% of 817 | +24% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 437 | 422 | -20% | -48% | 281 | -31% | -59% | 0 | - | - | 12% of 423 | +78% |
| yes | 869 | 830 | -1% | -0% | 673 | -5% | -1% | 0 | - | - | 3% of 831 | +135415% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 455 | 440 | -18% | -43% | 296 | -31% | -58% | 0 | - | - | 15% of 442 | +79% |
| yes | 851 | 812 | -2% | -0% | 658 | -4% | -1% | 0 | - | - | 2% of 812 | +138500% |
