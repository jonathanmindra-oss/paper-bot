# Coin tracker

Updated 2026-12-01 09:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1835 (each once, at first sight)
- Scam filter: 1228 pass, 607 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 182 | 169 | -25% | -28% | 143 | -47% | -60% | 50 | -48% | -65% | 29% of 171 | +54% |
| jup_trend | 1079 | 1072 | -4% | -0% | 994 | -8% | -1% | 537 | -4% | +0% | 4% of 1072 | +91692% |
| soltracker | 613 | 601 | -21% | -45% | 545 | -34% | -59% | 163 | -23% | -61% | 12% of 601 | +68% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1835 | 1805 | -11% | -1% | 1647 | -19% | -6% | 741 | -11% | -3% | 9% of 1807 | +55364% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 607 | 595 | -4% | -0% | 545 | -13% | -1% | 263 | -6% | -0% | 11% of 595 | +167248% |
| pass | 1228 | 1210 | -15% | -3% | 1102 | -22% | -10% | 478 | -14% | -7% | 8% of 1212 | +32% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 749 | 732 | -24% | -49% | 650 | -37% | -60% | 193 | -28% | -62% | 14% of 733 | +66% |
| yes | 1086 | 1073 | -2% | -0% | 997 | -7% | -1% | 548 | -5% | +0% | 5% of 1074 | +91416% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 756 | 733 | -21% | -44% | 653 | -36% | -58% | 204 | -28% | -61% | 16% of 735 | +66% |
| yes | 1079 | 1072 | -4% | -0% | 994 | -8% | -1% | 537 | -4% | +0% | 4% of 1072 | +91692% |
