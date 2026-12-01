# Coin tracker

Updated 2026-12-01 04:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1665 (each once, at first sight)
- Scam filter: 1112 pass, 553 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 147 | 140 | -24% | -29% | 126 | -47% | -58% | 16 | -39% | -71% | 31% of 142 | +48% |
| jup_trend | 1003 | 989 | -4% | -0% | 909 | -6% | -1% | 207 | -1% | +1% | 4% of 989 | +100264% |
| soltracker | 551 | 536 | -20% | -44% | 432 | -36% | -58% | 67 | -1% | -56% | 12% of 536 | +69% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1665 | 1630 | -11% | -1% | 1434 | -18% | -4% | 286 | -2% | -0% | 9% of 1632 | +63580% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 553 | 541 | -3% | -0% | 488 | -13% | -1% | 122 | +11% | +0% | 11% of 541 | +186775% |
| pass | 1112 | 1089 | -15% | -3% | 946 | -20% | -7% | 164 | -11% | -4% | 7% of 1091 | +29% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 661 | 637 | -24% | -47% | 517 | -38% | -60% | 76 | -9% | -59% | 13% of 638 | +67% |
| yes | 1004 | 993 | -2% | -0% | 917 | -6% | -1% | 210 | +1% | +1% | 5% of 994 | +99389% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 662 | 641 | -21% | -43% | 525 | -37% | -58% | 79 | -5% | -56% | 16% of 643 | +65% |
| yes | 1003 | 989 | -4% | -0% | 909 | -6% | -1% | 207 | -1% | +1% | 4% of 989 | +100264% |
