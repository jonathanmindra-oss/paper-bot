# Coin tracker

Updated 2026-12-01 07:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1779 (each once, at first sight)
- Scam filter: 1190 pass, 589 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 165 | 156 | -25% | -29% | 138 | -47% | -61% | 39 | -43% | -63% | 30% of 158 | +56% |
| jup_trend | 1063 | 1052 | -4% | -0% | 971 | -8% | -1% | 425 | -4% | +0% | 4% of 1052 | +93864% |
| soltracker | 588 | 576 | -20% | -45% | 500 | -33% | -58% | 132 | -18% | -61% | 12% of 576 | +68% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1779 | 1747 | -11% | -1% | 1574 | -18% | -5% | 589 | -9% | -2% | 9% of 1749 | +57930% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 589 | 575 | -3% | -0% | 525 | -13% | -1% | 220 | -2% | -0% | 11% of 575 | +173616% |
| pass | 1190 | 1172 | -15% | -3% | 1049 | -21% | -9% | 369 | -13% | -8% | 7% of 1174 | +31% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 718 | 698 | -23% | -47% | 597 | -36% | -60% | 154 | -23% | -62% | 13% of 699 | +67% |
| yes | 1061 | 1049 | -2% | -0% | 977 | -7% | -1% | 435 | -4% | +0% | 5% of 1050 | +93287% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 716 | 695 | -21% | -43% | 603 | -35% | -58% | 164 | -22% | -61% | 16% of 697 | +66% |
| yes | 1063 | 1052 | -4% | -0% | 971 | -8% | -1% | 425 | -4% | +0% | 4% of 1052 | +93864% |
