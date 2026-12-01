# Coin tracker

Updated 2026-12-01 07:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1777 (each once, at first sight)
- Scam filter: 1190 pass, 587 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 164 | 155 | -25% | -25% | 137 | -47% | -60% | 38 | -41% | -62% | 30% of 157 | +57% |
| jup_trend | 1062 | 1051 | -4% | -0% | 968 | -8% | -1% | 412 | -4% | +0% | 4% of 1051 | +94154% |
| soltracker | 588 | 576 | -20% | -45% | 495 | -32% | -58% | 124 | -16% | -61% | 12% of 576 | +68% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1777 | 1745 | -11% | -1% | 1565 | -18% | -5% | 567 | -9% | -2% | 9% of 1747 | +58263% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 587 | 575 | -3% | -0% | 524 | -13% | -1% | 211 | -2% | -0% | 11% of 575 | +173948% |
| pass | 1190 | 1170 | -15% | -3% | 1041 | -21% | -9% | 356 | -12% | -8% | 7% of 1172 | +31% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 717 | 697 | -23% | -47% | 591 | -36% | -60% | 146 | -22% | -63% | 13% of 698 | +66% |
| yes | 1060 | 1048 | -2% | -0% | 974 | -7% | -1% | 421 | -4% | +0% | 5% of 1049 | +93574% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 715 | 694 | -21% | -43% | 597 | -34% | -58% | 155 | -21% | -61% | 16% of 696 | +66% |
| yes | 1062 | 1051 | -4% | -0% | 968 | -8% | -1% | 412 | -4% | +0% | 4% of 1051 | +94154% |
