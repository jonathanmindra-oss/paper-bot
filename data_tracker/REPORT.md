# Coin tracker

Updated 2026-12-01 03:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1640 (each once, at first sight)
- Scam filter: 1098 pass, 542 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 145 | 138 | -25% | -34% | 119 | -48% | -60% | 5 | -71% | -89% | 31% of 140 | +50% |
| jup_trend | 994 | 987 | -5% | -0% | 899 | -6% | -1% | 103 | +1% | +2% | 4% of 987 | +101379% |
| soltracker | 536 | 518 | -20% | -45% | 420 | -36% | -59% | 54 | +16% | -45% | 12% of 518 | +70% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1640 | 1608 | -11% | -1% | 1409 | -17% | -3% | 161 | +4% | +0% | 9% of 1610 | +64708% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 542 | 538 | -3% | -0% | 482 | -13% | -1% | 65 | +29% | +2% | 11% of 538 | +189099% |
| pass | 1098 | 1070 | -15% | -3% | 927 | -20% | -7% | 96 | -13% | -3% | 7% of 1072 | +30% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 642 | 618 | -24% | -47% | 502 | -38% | -60% | 57 | +12% | -46% | 13% of 619 | +68% |
| yes | 998 | 990 | -2% | -0% | 907 | -6% | -1% | 104 | +0% | +2% | 5% of 991 | +100484% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 646 | 621 | -21% | -44% | 510 | -37% | -58% | 58 | +10% | -47% | 16% of 623 | +66% |
| yes | 994 | 987 | -5% | -0% | 899 | -6% | -1% | 103 | +1% | +2% | 4% of 987 | +101379% |
