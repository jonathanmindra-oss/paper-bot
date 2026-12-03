# Coin tracker

Updated 2026-12-03 11:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3640 (each once, at first sight)
- Scam filter: 2558 pass, 1082 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 537 | 524 | -4% | -28% | 481 | -44% | -60% | 327 | -46% | -67% | 32% of 528 | +88% |
| jup_trend | 1729 | 1726 | -8% | -0% | 1646 | -11% | -2% | 1440 | -12% | -2% | 9% of 1726 | +55392% |
| soltracker | 1485 | 1466 | -10% | -50% | 1395 | -15% | -59% | 1011 | -31% | -62% | 12% of 1466 | +137% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3640 | 3605 | -9% | -6% | 3415 | -16% | -24% | 2701 | -22% | -27% | 13% of 3609 | +26763% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1082 | 1070 | -0% | -1% | 1012 | -23% | -6% | 824 | -20% | -9% | 15% of 1070 | +90121% |
| pass | 2558 | 2535 | -12% | -10% | 2403 | -13% | -34% | 1877 | -23% | -37% | 12% of 2539 | +81% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1872 | 1846 | -11% | -50% | 1750 | -22% | -61% | 1253 | -35% | -64% | 15% of 1847 | +126% |
| yes | 1768 | 1759 | -6% | -0% | 1665 | -10% | -2% | 1448 | -11% | -2% | 11% of 1762 | +54760% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1911 | 1879 | -9% | -46% | 1769 | -20% | -58% | 1261 | -33% | -62% | 17% of 1883 | +125% |
| yes | 1729 | 1726 | -8% | -0% | 1646 | -11% | -2% | 1440 | -12% | -2% | 9% of 1726 | +55392% |
