# Coin tracker

Updated 2026-12-01 11:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1863 (each once, at first sight)
- Scam filter: 1250 pass, 613 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 190 | 180 | -24% | -27% | 147 | -47% | -63% | 54 | -50% | -66% | 29% of 182 | +54% |
| jup_trend | 1087 | 1079 | -4% | -0% | 1012 | -8% | -1% | 571 | -4% | +0% | 4% of 1079 | +90061% |
| soltracker | 627 | 613 | -20% | -44% | 556 | -34% | -59% | 185 | -27% | -61% | 12% of 613 | +67% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1863 | 1833 | -11% | -1% | 1679 | -19% | -6% | 801 | -12% | -3% | 9% of 1835 | +54309% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 613 | 607 | -4% | -0% | 558 | -14% | -1% | 287 | -7% | -0% | 12% of 607 | +163352% |
| pass | 1250 | 1226 | -15% | -3% | 1121 | -22% | -10% | 514 | -15% | -8% | 8% of 1228 | +31% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 769 | 748 | -24% | -47% | 667 | -37% | -60% | 217 | -31% | -63% | 14% of 749 | +65% |
| yes | 1094 | 1085 | -2% | -0% | 1012 | -7% | -1% | 584 | -5% | +0% | 5% of 1086 | +90061% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 776 | 754 | -21% | -43% | 667 | -36% | -59% | 230 | -31% | -62% | 16% of 756 | +65% |
| yes | 1087 | 1079 | -4% | -0% | 1012 | -8% | -1% | 571 | -4% | +0% | 4% of 1079 | +90061% |
