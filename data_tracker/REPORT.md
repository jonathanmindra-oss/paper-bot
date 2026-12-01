# Coin tracker

Updated 2026-12-01 01:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1560 (each once, at first sight)
- Scam filter: 1041 pass, 519 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 136 | 130 | -27% | -25% | 104 | -47% | -53% | 0 | - | - | 28% of 132 | +45% |
| jup_trend | 964 | 930 | -4% | -0% | 826 | -4% | -1% | 0 | - | - | 3% of 930 | +110336% |
| soltracker | 495 | 477 | -20% | -44% | 356 | -35% | -59% | 0 | - | - | 11% of 477 | +73% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1560 | 1502 | -11% | -1% | 1267 | -16% | -3% | 0 | - | - | 8% of 1504 | +71955% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 519 | 505 | -2% | -0% | 441 | -11% | -1% | 0 | - | - | 10% of 505 | +206678% |
| pass | 1041 | 997 | -15% | -3% | 826 | -18% | -6% | 0 | - | - | 7% of 999 | +27% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 590 | 567 | -24% | -46% | 423 | -36% | -60% | 0 | - | - | 13% of 568 | +69% |
| yes | 970 | 935 | -2% | -0% | 844 | -6% | -1% | 0 | - | - | 5% of 936 | +107983% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 596 | 572 | -21% | -42% | 441 | -37% | -59% | 0 | - | - | 15% of 574 | +67% |
| yes | 964 | 930 | -4% | -0% | 826 | -4% | -1% | 0 | - | - | 3% of 930 | +110336% |
