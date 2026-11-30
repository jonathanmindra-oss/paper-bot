# Coin tracker

Updated 2026-11-30 14:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1012 (each once, at first sight)
- Scam filter: 651 pass, 361 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 82 | 73 | -22% | -19% | 42 | -32% | -26% | 0 | - | - | 28% of 75 | +51% |
| jup_trend | 694 | 646 | -1% | -0% | 444 | -3% | -1% | 0 | - | - | 1% of 646 | +205250% |
| soltracker | 248 | 223 | -6% | -36% | 132 | -14% | -50% | 0 | - | - | 11% of 223 | +91% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1012 | 930 | -4% | -1% | 610 | -7% | -2% | 0 | - | - | 5% of 932 | +149417% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 361 | 334 | +3% | -0% | 222 | -2% | -1% | 0 | - | - | 8% of 334 | +410521% |
| pass | 651 | 596 | -7% | -1% | 388 | -10% | -3% | 0 | - | - | 4% of 598 | +23% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 300 | 270 | -12% | -39% | 155 | -20% | -53% | 0 | - | - | 12% of 271 | +85% |
| yes | 712 | 660 | -0% | -0% | 455 | -3% | -1% | 0 | - | - | 3% of 661 | +200289% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 318 | 284 | -9% | -34% | 166 | -18% | -48% | 0 | - | - | 15% of 286 | +83% |
| yes | 694 | 646 | -1% | -0% | 444 | -3% | -1% | 0 | - | - | 1% of 646 | +205250% |
