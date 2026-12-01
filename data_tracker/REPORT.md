# Coin tracker

Updated 2026-12-01 09:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1815 (each once, at first sight)
- Scam filter: 1216 pass, 599 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 174 | 167 | -25% | -28% | 140 | -46% | -58% | 48 | -48% | -65% | 29% of 169 | +56% |
| jup_trend | 1076 | 1066 | -4% | -0% | 989 | -8% | -1% | 516 | -4% | +0% | 4% of 1066 | +92155% |
| soltracker | 602 | 596 | -20% | -45% | 536 | -33% | -59% | 153 | -23% | -61% | 12% of 596 | +69% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1815 | 1792 | -11% | -1% | 1630 | -19% | -5% | 708 | -11% | -3% | 9% of 1794 | +55941% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 599 | 591 | -3% | -0% | 541 | -13% | -1% | 255 | -5% | -0% | 11% of 591 | +168484% |
| pass | 1216 | 1201 | -15% | -3% | 1089 | -22% | -10% | 453 | -14% | -8% | 8% of 1203 | +32% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 734 | 726 | -24% | -49% | 637 | -36% | -60% | 182 | -28% | -62% | 14% of 727 | +67% |
| yes | 1081 | 1066 | -2% | -0% | 993 | -7% | -1% | 526 | -5% | +0% | 5% of 1067 | +91784% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 739 | 726 | -21% | -44% | 641 | -35% | -58% | 192 | -28% | -61% | 16% of 728 | +67% |
| yes | 1076 | 1066 | -4% | -0% | 989 | -8% | -1% | 516 | -4% | +0% | 4% of 1066 | +92155% |
