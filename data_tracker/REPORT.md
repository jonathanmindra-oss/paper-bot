# Coin tracker

Updated 2026-12-01 04:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1674 (each once, at first sight)
- Scam filter: 1119 pass, 555 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 149 | 143 | -25% | -33% | 128 | -47% | -55% | 18 | -43% | -71% | 30% of 145 | +48% |
| jup_trend | 1010 | 994 | -4% | -0% | 914 | -7% | -1% | 247 | -3% | +1% | 4% of 994 | +99715% |
| soltracker | 551 | 536 | -20% | -44% | 442 | -36% | -58% | 82 | -13% | -61% | 12% of 536 | +68% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1674 | 1638 | -11% | -1% | 1449 | -18% | -4% | 343 | -7% | -1% | 8% of 1640 | +62922% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 555 | 542 | -3% | -0% | 491 | -13% | -1% | 142 | +5% | +0% | 11% of 542 | +185634% |
| pass | 1119 | 1096 | -15% | -3% | 958 | -21% | -8% | 201 | -15% | -6% | 7% of 1098 | +29% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 663 | 641 | -24% | -47% | 529 | -38% | -60% | 92 | -18% | -62% | 13% of 642 | +66% |
| yes | 1011 | 997 | -2% | -0% | 920 | -6% | -1% | 251 | -3% | +1% | 5% of 998 | +99065% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 664 | 644 | -21% | -43% | 535 | -38% | -58% | 96 | -17% | -61% | 16% of 646 | +64% |
| yes | 1010 | 994 | -4% | -0% | 914 | -7% | -1% | 247 | -3% | +1% | 4% of 994 | +99715% |
