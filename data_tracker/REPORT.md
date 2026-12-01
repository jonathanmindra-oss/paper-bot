# Coin tracker

Updated 2026-12-01 07:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1771 (each once, at first sight)
- Scam filter: 1186 pass, 585 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 164 | 155 | -25% | -25% | 137 | -47% | -60% | 37 | -41% | -63% | 30% of 157 | +57% |
| jup_trend | 1062 | 1048 | -4% | -0% | 968 | -8% | -1% | 405 | -4% | +0% | 4% of 1048 | +94154% |
| soltracker | 582 | 568 | -22% | -45% | 495 | -32% | -58% | 124 | -16% | -61% | 12% of 568 | +68% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1771 | 1734 | -11% | -1% | 1565 | -18% | -5% | 559 | -8% | -2% | 9% of 1736 | +58263% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 585 | 572 | -3% | -0% | 524 | -13% | -1% | 206 | -2% | +0% | 11% of 572 | +173948% |
| pass | 1186 | 1162 | -15% | -3% | 1041 | -21% | -9% | 353 | -12% | -8% | 7% of 1164 | +31% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 711 | 689 | -25% | -49% | 591 | -36% | -60% | 146 | -22% | -63% | 13% of 690 | +66% |
| yes | 1060 | 1045 | -2% | -0% | 974 | -7% | -1% | 413 | -4% | +0% | 5% of 1046 | +93574% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 709 | 686 | -22% | -44% | 597 | -34% | -58% | 154 | -21% | -61% | 16% of 688 | +66% |
| yes | 1062 | 1048 | -4% | -0% | 968 | -8% | -1% | 405 | -4% | +0% | 4% of 1048 | +94154% |
