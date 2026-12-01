# Coin tracker

Updated 2026-12-01 06:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1749 (each once, at first sight)
- Scam filter: 1174 pass, 575 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 158 | 150 | -25% | -29% | 133 | -48% | -60% | 34 | -40% | -63% | 30% of 152 | +49% |
| jup_trend | 1052 | 1026 | -5% | -0% | 953 | -8% | -1% | 383 | -4% | +0% | 4% of 1026 | +95636% |
| soltracker | 576 | 561 | -22% | -45% | 485 | -32% | -58% | 115 | -14% | -62% | 12% of 561 | +69% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1749 | 1700 | -12% | -1% | 1536 | -18% | -4% | 526 | -8% | -2% | 9% of 1702 | +59361% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 575 | 563 | -4% | -0% | 514 | -12% | -1% | 195 | -2% | -0% | 11% of 563 | +177330% |
| pass | 1174 | 1137 | -15% | -3% | 1022 | -20% | -8% | 331 | -12% | -6% | 7% of 1139 | +31% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 699 | 674 | -25% | -49% | 577 | -35% | -60% | 136 | -20% | -63% | 13% of 675 | +67% |
| yes | 1050 | 1026 | -2% | -0% | 959 | -7% | -1% | 390 | -4% | +0% | 5% of 1027 | +95037% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 697 | 674 | -22% | -44% | 583 | -34% | -58% | 143 | -19% | -63% | 16% of 676 | +65% |
| yes | 1052 | 1026 | -5% | -0% | 953 | -8% | -1% | 383 | -4% | +0% | 4% of 1026 | +95636% |
