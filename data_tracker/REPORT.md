# Coin tracker

Updated 2026-12-01 09:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1822 (each once, at first sight)
- Scam filter: 1219 pass, 603 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 179 | 168 | -25% | -30% | 142 | -46% | -58% | 48 | -48% | -65% | 29% of 170 | +55% |
| jup_trend | 1078 | 1068 | -4% | -0% | 993 | -8% | -1% | 524 | -4% | +0% | 4% of 1068 | +91784% |
| soltracker | 602 | 596 | -20% | -45% | 536 | -33% | -59% | 163 | -23% | -61% | 12% of 596 | +69% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1822 | 1795 | -11% | -1% | 1636 | -19% | -5% | 726 | -11% | -3% | 9% of 1797 | +55736% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 603 | 593 | -4% | -0% | 542 | -13% | -1% | 258 | -5% | -0% | 11% of 593 | +168173% |
| pass | 1219 | 1202 | -15% | -4% | 1094 | -22% | -10% | 468 | -14% | -7% | 8% of 1204 | +32% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 737 | 727 | -24% | -49% | 639 | -36% | -60% | 192 | -28% | -62% | 14% of 728 | +67% |
| yes | 1085 | 1068 | -2% | -0% | 997 | -7% | -1% | 534 | -5% | +0% | 5% of 1069 | +91416% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 744 | 727 | -21% | -44% | 643 | -35% | -58% | 202 | -28% | -61% | 16% of 729 | +66% |
| yes | 1078 | 1068 | -4% | -0% | 993 | -8% | -1% | 524 | -4% | +0% | 4% of 1068 | +91784% |
