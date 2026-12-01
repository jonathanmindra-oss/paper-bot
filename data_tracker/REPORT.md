# Coin tracker

Updated 2026-12-01 03:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1638 (each once, at first sight)
- Scam filter: 1096 pass, 542 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 144 | 138 | -25% | -34% | 118 | -47% | -58% | 3 | -91% | -89% | 31% of 140 | +50% |
| jup_trend | 993 | 985 | -4% | -0% | 896 | -6% | -1% | 63 | +2% | +2% | 4% of 985 | +101718% |
| soltracker | 536 | 518 | -20% | -45% | 420 | -36% | -59% | 54 | +16% | -45% | 12% of 518 | +70% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1638 | 1606 | -11% | -1% | 1406 | -17% | -3% | 119 | +7% | -0% | 9% of 1608 | +64846% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 542 | 537 | -3% | -0% | 482 | -13% | -1% | 50 | +38% | +2% | 11% of 537 | +189099% |
| pass | 1096 | 1069 | -15% | -3% | 924 | -20% | -7% | 69 | -16% | -9% | 7% of 1071 | +30% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 640 | 617 | -24% | -47% | 500 | -38% | -60% | 56 | +14% | -45% | 13% of 618 | +68% |
| yes | 998 | 989 | -2% | -0% | 906 | -6% | -1% | 63 | +0% | +2% | 5% of 990 | +100595% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 645 | 621 | -21% | -44% | 510 | -37% | -58% | 56 | +12% | -47% | 16% of 623 | +66% |
| yes | 993 | 985 | -4% | -0% | 896 | -6% | -1% | 63 | +2% | +2% | 4% of 985 | +101718% |
