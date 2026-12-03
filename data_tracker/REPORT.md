# Coin tracker

Updated 2026-12-03 12:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3687 (each once, at first sight)
- Scam filter: 2595 pass, 1092 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 550 | 534 | -4% | -27% | 489 | -43% | -60% | 341 | -47% | -68% | 32% of 538 | +89% |
| jup_trend | 1743 | 1730 | -8% | -0% | 1686 | -11% | -2% | 1449 | -13% | -2% | 9% of 1730 | +54079% |
| soltracker | 1508 | 1485 | -10% | -50% | 1412 | -16% | -59% | 1036 | -31% | -62% | 12% of 1485 | +136% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3687 | 3638 | -9% | -6% | 3477 | -16% | -24% | 2746 | -22% | -29% | 13% of 3642 | +26287% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1092 | 1082 | -0% | -1% | 1029 | -23% | -7% | 837 | -21% | -9% | 15% of 1082 | +88633% |
| pass | 2595 | 2556 | -12% | -10% | 2448 | -13% | -33% | 1909 | -23% | -39% | 12% of 2560 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1905 | 1872 | -11% | -50% | 1771 | -22% | -61% | 1285 | -35% | -64% | 15% of 1873 | +125% |
| yes | 1782 | 1766 | -6% | -0% | 1706 | -10% | -2% | 1461 | -11% | -2% | 11% of 1769 | +53445% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1944 | 1908 | -9% | -46% | 1791 | -20% | -58% | 1297 | -33% | -62% | 17% of 1912 | +124% |
| yes | 1743 | 1730 | -8% | -0% | 1686 | -11% | -2% | 1449 | -13% | -2% | 9% of 1730 | +54079% |
