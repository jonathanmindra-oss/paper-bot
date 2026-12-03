# Coin tracker

Updated 2026-12-03 16:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3787 (each once, at first sight)
- Scam filter: 2663 pass, 1124 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 583 | 574 | -5% | -24% | 519 | -40% | -57% | 362 | -48% | -69% | 32% of 578 | +90% |
| jup_trend | 1758 | 1753 | -8% | -0% | 1721 | -11% | -2% | 1482 | -13% | -3% | 9% of 1753 | +52980% |
| soltracker | 1560 | 1538 | -11% | -51% | 1452 | -17% | -59% | 1105 | -33% | -62% | 12% of 1538 | +134% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3787 | 3751 | -9% | -6% | 3581 | -16% | -24% | 2862 | -24% | -33% | 13% of 3755 | +25525% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1124 | 1117 | -1% | -1% | 1066 | -23% | -7% | 876 | -22% | -11% | 16% of 1117 | +85559% |
| pass | 2663 | 2634 | -12% | -10% | 2515 | -13% | -33% | 1986 | -25% | -42% | 12% of 2638 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1973 | 1950 | -12% | -50% | 1828 | -22% | -61% | 1371 | -37% | -64% | 15% of 1951 | +124% |
| yes | 1814 | 1801 | -6% | -0% | 1753 | -10% | -2% | 1491 | -12% | -2% | 11% of 1804 | +52014% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2029 | 1998 | -10% | -46% | 1860 | -21% | -58% | 1380 | -35% | -62% | 17% of 2002 | +122% |
| yes | 1758 | 1753 | -8% | -0% | 1721 | -11% | -2% | 1482 | -13% | -3% | 9% of 1753 | +52980% |
