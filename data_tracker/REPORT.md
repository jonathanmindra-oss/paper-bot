# Coin tracker

Updated 2026-12-03 09:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3575 (each once, at first sight)
- Scam filter: 2511 pass, 1064 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 521 | 502 | -4% | -28% | 462 | -45% | -60% | 319 | -46% | -68% | 32% of 506 | +87% |
| jup_trend | 1713 | 1708 | -8% | -0% | 1614 | -12% | -2% | 1428 | -12% | -2% | 9% of 1708 | +56489% |
| soltracker | 1452 | 1440 | -10% | -50% | 1356 | -15% | -60% | 982 | -30% | -62% | 12% of 1440 | +134% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3575 | 3540 | -9% | -6% | 3327 | -16% | -24% | 2654 | -22% | -26% | 13% of 3544 | +27467% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1064 | 1054 | -0% | -1% | 985 | -22% | -6% | 805 | -19% | -7% | 15% of 1054 | +92587% |
| pass | 2511 | 2486 | -12% | -10% | 2342 | -13% | -34% | 1849 | -23% | -37% | 12% of 2490 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1828 | 1805 | -11% | -50% | 1699 | -21% | -61% | 1218 | -35% | -64% | 15% of 1806 | +124% |
| yes | 1747 | 1735 | -6% | -0% | 1628 | -10% | -2% | 1436 | -10% | -2% | 11% of 1738 | +56003% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1862 | 1832 | -9% | -46% | 1713 | -20% | -58% | 1226 | -32% | -62% | 17% of 1836 | +123% |
| yes | 1713 | 1708 | -8% | -0% | 1614 | -12% | -2% | 1428 | -12% | -2% | 9% of 1708 | +56489% |
