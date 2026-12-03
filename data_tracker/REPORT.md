# Coin tracker

Updated 2026-12-03 12:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3669 (each once, at first sight)
- Scam filter: 2584 pass, 1085 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 548 | 533 | -4% | -28% | 489 | -43% | -60% | 340 | -47% | -68% | 32% of 537 | +89% |
| jup_trend | 1742 | 1729 | -8% | -0% | 1686 | -11% | -2% | 1447 | -13% | -2% | 9% of 1729 | +54079% |
| soltracker | 1492 | 1485 | -10% | -50% | 1412 | -16% | -59% | 1036 | -31% | -62% | 12% of 1485 | +136% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3669 | 3636 | -9% | -6% | 3477 | -16% | -24% | 2743 | -22% | -29% | 13% of 3640 | +26287% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1085 | 1082 | -0% | -1% | 1029 | -23% | -7% | 837 | -21% | -9% | 15% of 1082 | +88633% |
| pass | 2584 | 2554 | -12% | -10% | 2448 | -13% | -33% | 1906 | -23% | -39% | 12% of 2558 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1888 | 1871 | -11% | -50% | 1771 | -22% | -61% | 1284 | -35% | -64% | 15% of 1872 | +125% |
| yes | 1781 | 1765 | -6% | -0% | 1706 | -10% | -2% | 1459 | -11% | -2% | 11% of 1768 | +53445% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1927 | 1907 | -9% | -46% | 1791 | -20% | -58% | 1296 | -33% | -62% | 17% of 1911 | +124% |
| yes | 1742 | 1729 | -8% | -0% | 1686 | -11% | -2% | 1447 | -13% | -2% | 9% of 1729 | +54079% |
