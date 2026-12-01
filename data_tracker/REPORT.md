# Coin tracker

Updated 2026-12-01 09:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1823 (each once, at first sight)
- Scam filter: 1220 pass, 603 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 179 | 168 | -25% | -30% | 143 | -47% | -60% | 49 | -49% | -66% | 29% of 170 | +54% |
| jup_trend | 1079 | 1068 | -4% | -0% | 994 | -8% | -1% | 534 | -4% | +0% | 4% of 1068 | +91692% |
| soltracker | 602 | 596 | -20% | -45% | 536 | -33% | -59% | 163 | -23% | -61% | 12% of 596 | +69% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1823 | 1795 | -11% | -1% | 1638 | -19% | -5% | 737 | -11% | -3% | 9% of 1797 | +55668% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 603 | 593 | -4% | -0% | 542 | -13% | -1% | 261 | -6% | -0% | 11% of 593 | +168173% |
| pass | 1220 | 1202 | -15% | -4% | 1096 | -22% | -10% | 476 | -14% | -7% | 8% of 1204 | +32% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 737 | 727 | -24% | -49% | 641 | -36% | -60% | 193 | -28% | -62% | 14% of 728 | +67% |
| yes | 1086 | 1068 | -2% | -0% | 997 | -7% | -1% | 544 | -5% | +0% | 5% of 1069 | +91416% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 744 | 727 | -21% | -44% | 644 | -35% | -58% | 203 | -28% | -61% | 16% of 729 | +66% |
| yes | 1079 | 1068 | -4% | -0% | 994 | -8% | -1% | 534 | -4% | +0% | 4% of 1068 | +91692% |
