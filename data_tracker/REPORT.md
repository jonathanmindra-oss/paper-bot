# Coin tracker

Updated 2026-12-01 00:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1547 (each once, at first sight)
- Scam filter: 1032 pass, 515 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 136 | 129 | -27% | -25% | 104 | -47% | -53% | 0 | - | - | 27% of 131 | +45% |
| jup_trend | 961 | 930 | -4% | -0% | 823 | -4% | -1% | 0 | - | - | 3% of 930 | +110738% |
| soltracker | 485 | 466 | -20% | -44% | 356 | -35% | -59% | 0 | - | - | 11% of 466 | +73% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1547 | 1490 | -10% | -1% | 1264 | -16% | -3% | 0 | - | - | 8% of 1492 | +72126% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 515 | 502 | -1% | -0% | 439 | -11% | -1% | 0 | - | - | 10% of 502 | +207619% |
| pass | 1032 | 988 | -15% | -2% | 825 | -18% | -6% | 0 | - | - | 7% of 990 | +27% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 580 | 556 | -23% | -46% | 423 | -36% | -60% | 0 | - | - | 12% of 557 | +69% |
| yes | 967 | 934 | -3% | -0% | 841 | -5% | -1% | 0 | - | - | 5% of 935 | +108368% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 586 | 560 | -21% | -42% | 441 | -37% | -59% | 0 | - | - | 15% of 562 | +67% |
| yes | 961 | 930 | -4% | -0% | 823 | -4% | -1% | 0 | - | - | 3% of 930 | +110738% |
