# Coin tracker

Updated 2026-12-01 17:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2108 (each once, at first sight)
- Scam filter: 1436 pass, 672 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 230 | 224 | -22% | -24% | 189 | -47% | -57% | 94 | -52% | -68% | 30% of 226 | +55% |
| jup_trend | 1197 | 1174 | -5% | -0% | 1089 | -9% | -1% | 785 | -4% | +0% | 5% of 1174 | +83696% |
| soltracker | 740 | 715 | -22% | -47% | 633 | -35% | -59% | 326 | -34% | -61% | 12% of 715 | +73% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2108 | 2056 | -12% | -2% | 1870 | -20% | -6% | 1190 | -15% | -6% | 9% of 2058 | +48769% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 672 | 660 | -5% | -0% | 616 | -15% | -1% | 412 | -11% | -1% | 12% of 660 | +147978% |
| pass | 1436 | 1396 | -16% | -4% | 1254 | -23% | -12% | 778 | -17% | -10% | 8% of 1398 | +36% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 910 | 880 | -24% | -48% | 774 | -39% | -61% | 387 | -37% | -63% | 14% of 881 | +72% |
| yes | 1198 | 1176 | -3% | -0% | 1096 | -8% | -1% | 803 | -5% | +0% | 6% of 1177 | +83160% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 911 | 882 | -21% | -44% | 781 | -37% | -59% | 405 | -37% | -63% | 16% of 884 | +70% |
| yes | 1197 | 1174 | -5% | -0% | 1089 | -9% | -1% | 785 | -4% | +0% | 5% of 1174 | +83696% |
