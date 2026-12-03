# Coin tracker

Updated 2026-12-03 12:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3644 (each once, at first sight)
- Scam filter: 2562 pass, 1082 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 539 | 525 | -4% | -28% | 484 | -44% | -60% | 331 | -46% | -68% | 32% of 529 | +88% |
| jup_trend | 1731 | 1726 | -8% | -0% | 1657 | -11% | -2% | 1444 | -13% | -2% | 9% of 1726 | +55025% |
| soltracker | 1485 | 1466 | -10% | -50% | 1395 | -15% | -59% | 1021 | -31% | -62% | 12% of 1466 | +137% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3644 | 3606 | -9% | -6% | 3429 | -16% | -24% | 2717 | -22% | -28% | 13% of 3610 | +26654% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1082 | 1070 | -0% | -1% | 1014 | -23% | -6% | 830 | -20% | -9% | 16% of 1070 | +89943% |
| pass | 2562 | 2536 | -12% | -10% | 2415 | -13% | -33% | 1887 | -23% | -38% | 12% of 2540 | +81% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1874 | 1847 | -11% | -50% | 1752 | -22% | -61% | 1265 | -35% | -64% | 15% of 1848 | +126% |
| yes | 1770 | 1759 | -6% | -0% | 1677 | -10% | -2% | 1452 | -11% | -2% | 11% of 1762 | +54369% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1913 | 1880 | -9% | -46% | 1772 | -20% | -58% | 1273 | -33% | -62% | 17% of 1884 | +125% |
| yes | 1731 | 1726 | -8% | -0% | 1657 | -11% | -2% | 1444 | -13% | -2% | 9% of 1726 | +55025% |
