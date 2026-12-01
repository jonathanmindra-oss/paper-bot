# Coin tracker

Updated 2026-12-01 04:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1670 (each once, at first sight)
- Scam filter: 1115 pass, 555 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 147 | 142 | -24% | -29% | 127 | -47% | -55% | 18 | -43% | -71% | 31% of 144 | +48% |
| jup_trend | 1008 | 993 | -4% | -0% | 911 | -7% | -1% | 238 | -2% | +1% | 4% of 993 | +100044% |
| soltracker | 551 | 536 | -20% | -44% | 442 | -36% | -58% | 82 | -13% | -61% | 12% of 536 | +68% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1670 | 1636 | -11% | -1% | 1446 | -18% | -4% | 334 | -6% | -1% | 8% of 1638 | +63053% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 555 | 542 | -3% | -0% | 491 | -13% | -1% | 137 | +6% | +0% | 11% of 542 | +185634% |
| pass | 1115 | 1094 | -15% | -3% | 955 | -21% | -8% | 197 | -15% | -5% | 7% of 1096 | +29% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 661 | 639 | -24% | -47% | 527 | -38% | -59% | 92 | -18% | -62% | 13% of 640 | +66% |
| yes | 1009 | 997 | -2% | -0% | 919 | -6% | -1% | 242 | -2% | +1% | 5% of 998 | +99173% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 662 | 643 | -21% | -43% | 535 | -38% | -58% | 96 | -17% | -61% | 16% of 645 | +64% |
| yes | 1008 | 993 | -4% | -0% | 911 | -7% | -1% | 238 | -2% | +1% | 4% of 993 | +100044% |
