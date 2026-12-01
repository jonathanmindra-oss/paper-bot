# Coin tracker

Updated 2026-12-01 07:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1767 (each once, at first sight)
- Scam filter: 1185 pass, 582 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 163 | 154 | -25% | -29% | 136 | -47% | -61% | 37 | -41% | -63% | 30% of 156 | +57% |
| jup_trend | 1059 | 1043 | -4% | -0% | 968 | -8% | -1% | 404 | -4% | +0% | 4% of 1043 | +94154% |
| soltracker | 582 | 568 | -22% | -45% | 495 | -32% | -58% | 124 | -16% | -61% | 12% of 568 | +68% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1767 | 1728 | -12% | -1% | 1564 | -18% | -5% | 558 | -8% | -2% | 9% of 1730 | +58300% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 582 | 570 | -4% | -0% | 523 | -13% | -1% | 206 | -2% | +0% | 11% of 570 | +174280% |
| pass | 1185 | 1158 | -15% | -3% | 1041 | -21% | -9% | 352 | -12% | -8% | 7% of 1160 | +31% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 710 | 687 | -25% | -49% | 590 | -36% | -60% | 146 | -22% | -63% | 14% of 688 | +67% |
| yes | 1057 | 1041 | -2% | -0% | 974 | -7% | -1% | 412 | -4% | +0% | 5% of 1042 | +93574% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 708 | 685 | -22% | -44% | 596 | -34% | -58% | 154 | -21% | -61% | 16% of 687 | +66% |
| yes | 1059 | 1043 | -4% | -0% | 968 | -8% | -1% | 404 | -4% | +0% | 4% of 1043 | +94154% |
