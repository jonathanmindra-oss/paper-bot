# Coin tracker

Updated 2026-12-01 11:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1864 (each once, at first sight)
- Scam filter: 1250 pass, 614 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 191 | 180 | -24% | -27% | 147 | -47% | -63% | 56 | -48% | -65% | 29% of 182 | +54% |
| jup_trend | 1087 | 1082 | -4% | -0% | 1018 | -8% | -1% | 573 | -4% | +0% | 4% of 1082 | +89531% |
| soltracker | 627 | 613 | -20% | -44% | 556 | -34% | -59% | 198 | -29% | -61% | 12% of 613 | +67% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1864 | 1836 | -11% | -1% | 1685 | -19% | -6% | 818 | -13% | -4% | 9% of 1838 | +54116% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 614 | 607 | -4% | -0% | 559 | -14% | -1% | 296 | -9% | -0% | 12% of 607 | +163060% |
| pass | 1250 | 1229 | -15% | -3% | 1126 | -22% | -10% | 522 | -15% | -8% | 8% of 1231 | +31% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 769 | 749 | -24% | -47% | 668 | -37% | -60% | 231 | -32% | -63% | 14% of 750 | +65% |
| yes | 1095 | 1087 | -2% | -0% | 1017 | -7% | -1% | 587 | -5% | +0% | 5% of 1088 | +89618% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 777 | 754 | -21% | -43% | 667 | -36% | -59% | 245 | -33% | -62% | 16% of 756 | +65% |
| yes | 1087 | 1082 | -4% | -0% | 1018 | -8% | -1% | 573 | -4% | +0% | 4% of 1082 | +89531% |
