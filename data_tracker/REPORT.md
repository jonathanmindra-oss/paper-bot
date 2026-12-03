# Coin tracker

Updated 2026-12-03 08:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3527 (each once, at first sight)
- Scam filter: 2478 pass, 1049 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 503 | 492 | -4% | -29% | 450 | -44% | -59% | 314 | -47% | -68% | 33% of 496 | +89% |
| jup_trend | 1704 | 1690 | -8% | -0% | 1598 | -12% | -2% | 1417 | -12% | -2% | 9% of 1690 | +57054% |
| soltracker | 1430 | 1412 | -9% | -50% | 1328 | -16% | -60% | 956 | -30% | -62% | 12% of 1412 | +133% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3527 | 3484 | -8% | -6% | 3274 | -16% | -24% | 2613 | -21% | -25% | 13% of 3488 | +27910% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1049 | 1034 | +0% | -1% | 976 | -22% | -6% | 796 | -19% | -7% | 15% of 1034 | +93441% |
| pass | 2478 | 2450 | -12% | -10% | 2298 | -14% | -33% | 1817 | -22% | -36% | 12% of 2454 | +77% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1794 | 1773 | -11% | -50% | 1664 | -22% | -61% | 1187 | -34% | -64% | 15% of 1774 | +123% |
| yes | 1733 | 1711 | -6% | -0% | 1610 | -10% | -2% | 1426 | -10% | -2% | 11% of 1714 | +56629% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1823 | 1794 | -9% | -46% | 1676 | -21% | -58% | 1196 | -32% | -62% | 17% of 1798 | +121% |
| yes | 1704 | 1690 | -8% | -0% | 1598 | -12% | -2% | 1417 | -12% | -2% | 9% of 1690 | +57054% |
