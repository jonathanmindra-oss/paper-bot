# Coin tracker

Updated 2026-12-01 07:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1764 (each once, at first sight)
- Scam filter: 1184 pass, 580 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 161 | 151 | -25% | -25% | 135 | -47% | -60% | 37 | -41% | -63% | 29% of 153 | +58% |
| jup_trend | 1058 | 1034 | -5% | -0% | 965 | -8% | -1% | 395 | -4% | +0% | 4% of 1034 | +94447% |
| soltracker | 582 | 568 | -22% | -45% | 495 | -32% | -58% | 115 | -14% | -62% | 12% of 568 | +68% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1764 | 1716 | -12% | -1% | 1560 | -18% | -5% | 541 | -8% | -2% | 9% of 1718 | +58449% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 580 | 567 | -4% | -0% | 521 | -12% | -1% | 201 | -2% | -0% | 11% of 567 | +174949% |
| pass | 1184 | 1149 | -15% | -4% | 1039 | -21% | -9% | 340 | -12% | -7% | 7% of 1151 | +31% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 708 | 684 | -25% | -49% | 590 | -36% | -60% | 137 | -21% | -63% | 13% of 685 | +67% |
| yes | 1056 | 1032 | -2% | -0% | 970 | -7% | -1% | 404 | -4% | +0% | 5% of 1033 | +93960% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 706 | 682 | -22% | -44% | 595 | -34% | -58% | 146 | -20% | -62% | 16% of 684 | +66% |
| yes | 1058 | 1034 | -5% | -0% | 965 | -8% | -1% | 395 | -4% | +0% | 4% of 1034 | +94447% |
