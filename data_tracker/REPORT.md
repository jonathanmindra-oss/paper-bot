# Coin tracker

Updated 2026-12-01 10:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1851 (each once, at first sight)
- Scam filter: 1241 pass, 610 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 185 | 177 | -25% | -28% | 147 | -47% | -63% | 54 | -50% | -66% | 29% of 179 | +54% |
| jup_trend | 1084 | 1079 | -4% | -0% | 1010 | -8% | -1% | 569 | -4% | +0% | 4% of 1079 | +90240% |
| soltracker | 622 | 602 | -21% | -45% | 551 | -34% | -59% | 185 | -27% | -61% | 12% of 602 | +68% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1851 | 1821 | -11% | -1% | 1672 | -19% | -6% | 799 | -12% | -3% | 9% of 1823 | +54537% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 610 | 603 | -4% | -0% | 555 | -13% | -1% | 286 | -7% | -0% | 11% of 603 | +164235% |
| pass | 1241 | 1218 | -15% | -3% | 1117 | -22% | -10% | 513 | -15% | -8% | 8% of 1220 | +31% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 761 | 736 | -24% | -49% | 662 | -37% | -60% | 217 | -31% | -63% | 14% of 737 | +66% |
| yes | 1090 | 1085 | -2% | -0% | 1010 | -7% | -1% | 582 | -5% | +0% | 5% of 1086 | +90239% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 767 | 742 | -21% | -44% | 662 | -36% | -59% | 230 | -31% | -62% | 16% of 744 | +66% |
| yes | 1084 | 1079 | -4% | -0% | 1010 | -8% | -1% | 569 | -4% | +0% | 4% of 1079 | +90240% |
