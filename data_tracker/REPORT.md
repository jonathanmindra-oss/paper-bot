# Coin tracker

Updated 2026-12-01 10:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1853 (each once, at first sight)
- Scam filter: 1242 pass, 611 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 187 | 178 | -24% | -27% | 147 | -47% | -63% | 54 | -50% | -66% | 29% of 180 | +54% |
| jup_trend | 1084 | 1079 | -4% | -0% | 1010 | -8% | -1% | 570 | -4% | +0% | 4% of 1079 | +90240% |
| soltracker | 622 | 602 | -21% | -45% | 551 | -34% | -59% | 185 | -27% | -61% | 12% of 602 | +68% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1853 | 1822 | -11% | -1% | 1672 | -19% | -6% | 800 | -12% | -3% | 9% of 1824 | +54537% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 611 | 604 | -4% | -0% | 555 | -13% | -1% | 286 | -7% | -0% | 11% of 604 | +164235% |
| pass | 1242 | 1218 | -15% | -3% | 1117 | -22% | -10% | 514 | -15% | -8% | 8% of 1220 | +31% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 762 | 737 | -24% | -49% | 662 | -37% | -60% | 217 | -31% | -63% | 14% of 738 | +66% |
| yes | 1091 | 1085 | -2% | -0% | 1010 | -7% | -1% | 583 | -5% | +0% | 5% of 1086 | +90239% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 769 | 743 | -21% | -43% | 662 | -36% | -59% | 230 | -31% | -62% | 16% of 745 | +66% |
| yes | 1084 | 1079 | -4% | -0% | 1010 | -8% | -1% | 570 | -4% | +0% | 4% of 1079 | +90240% |
