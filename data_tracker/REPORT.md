# Coin tracker

Updated 2026-12-03 11:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3628 (each once, at first sight)
- Scam filter: 2550 pass, 1078 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 537 | 524 | -4% | -28% | 480 | -44% | -60% | 327 | -46% | -67% | 32% of 528 | +88% |
| jup_trend | 1729 | 1726 | -8% | -0% | 1641 | -11% | -2% | 1440 | -12% | -2% | 9% of 1726 | +55561% |
| soltracker | 1473 | 1466 | -10% | -50% | 1383 | -15% | -59% | 1011 | -31% | -62% | 12% of 1466 | +138% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3628 | 3605 | -9% | -6% | 3398 | -16% | -24% | 2701 | -22% | -27% | 13% of 3609 | +26897% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1078 | 1070 | -0% | -1% | 1010 | -23% | -6% | 824 | -20% | -9% | 15% of 1070 | +90299% |
| pass | 2550 | 2535 | -12% | -10% | 2388 | -13% | -34% | 1877 | -23% | -37% | 12% of 2539 | +81% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1860 | 1846 | -11% | -50% | 1737 | -21% | -61% | 1253 | -35% | -64% | 15% of 1847 | +126% |
| yes | 1768 | 1759 | -6% | -0% | 1661 | -10% | -2% | 1448 | -11% | -2% | 11% of 1762 | +54892% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1899 | 1879 | -9% | -46% | 1757 | -20% | -58% | 1261 | -33% | -62% | 17% of 1883 | +125% |
| yes | 1729 | 1726 | -8% | -0% | 1641 | -11% | -2% | 1440 | -12% | -2% | 9% of 1726 | +55561% |
