# Coin tracker

Updated 2026-12-01 10:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1850 (each once, at first sight)
- Scam filter: 1241 pass, 609 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 184 | 177 | -25% | -28% | 145 | -47% | -63% | 54 | -50% | -66% | 29% of 179 | +55% |
| jup_trend | 1084 | 1078 | -4% | -0% | 1008 | -8% | -1% | 569 | -4% | +0% | 4% of 1078 | +90419% |
| soltracker | 622 | 602 | -21% | -45% | 551 | -34% | -59% | 185 | -27% | -61% | 12% of 602 | +68% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1850 | 1820 | -11% | -1% | 1668 | -19% | -6% | 799 | -12% | -3% | 9% of 1822 | +54667% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 609 | 603 | -4% | -0% | 555 | -13% | -1% | 286 | -7% | -0% | 11% of 603 | +164235% |
| pass | 1241 | 1217 | -15% | -3% | 1113 | -22% | -10% | 513 | -15% | -8% | 8% of 1219 | +31% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 760 | 736 | -24% | -49% | 660 | -37% | -60% | 217 | -31% | -63% | 14% of 737 | +66% |
| yes | 1090 | 1084 | -2% | -0% | 1008 | -7% | -1% | 582 | -5% | +0% | 5% of 1085 | +90419% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 766 | 742 | -21% | -44% | 660 | -36% | -59% | 230 | -31% | -62% | 16% of 744 | +66% |
| yes | 1084 | 1078 | -4% | -0% | 1008 | -8% | -1% | 569 | -4% | +0% | 4% of 1078 | +90419% |
