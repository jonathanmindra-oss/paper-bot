# Coin tracker

Updated 2026-11-30 13:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 998 (each once, at first sight)
- Scam filter: 640 pass, 358 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 81 | 72 | -22% | -19% | 42 | -32% | -26% | 0 | - | - | 27% of 74 | +51% |
| jup_trend | 681 | 640 | -1% | -0% | 435 | -3% | -1% | 0 | - | - | 1% of 640 | +209496% |
| soltracker | 248 | 223 | -6% | -36% | 132 | -14% | -50% | 0 | - | - | 11% of 223 | +91% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 998 | 923 | -4% | -1% | 601 | -7% | -2% | 0 | - | - | 5% of 925 | +151655% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 358 | 333 | +3% | -0% | 222 | -2% | -1% | 0 | - | - | 8% of 333 | +410521% |
| pass | 640 | 590 | -7% | -1% | 379 | -10% | -3% | 0 | - | - | 3% of 592 | +24% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 300 | 270 | -12% | -39% | 155 | -20% | -53% | 0 | - | - | 12% of 271 | +85% |
| yes | 698 | 653 | -0% | -0% | 446 | -3% | -1% | 0 | - | - | 2% of 654 | +204330% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 317 | 283 | -9% | -34% | 166 | -18% | -48% | 0 | - | - | 15% of 285 | +83% |
| yes | 681 | 640 | -1% | -0% | 435 | -3% | -1% | 0 | - | - | 1% of 640 | +209496% |
