# Coin tracker

Updated 2026-12-03 08:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3530 (each once, at first sight)
- Scam filter: 2481 pass, 1049 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 504 | 494 | -4% | -29% | 454 | -44% | -59% | 316 | -46% | -68% | 33% of 498 | +88% |
| jup_trend | 1706 | 1692 | -8% | -0% | 1600 | -12% | -2% | 1418 | -12% | -2% | 9% of 1692 | +56983% |
| soltracker | 1430 | 1412 | -9% | -50% | 1333 | -16% | -60% | 956 | -30% | -62% | 12% of 1412 | +133% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3530 | 3488 | -8% | -6% | 3285 | -16% | -24% | 2616 | -21% | -25% | 13% of 3492 | +27817% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1049 | 1037 | +0% | -1% | 978 | -22% | -6% | 797 | -19% | -7% | 15% of 1037 | +93250% |
| pass | 2481 | 2451 | -12% | -10% | 2307 | -14% | -33% | 1819 | -22% | -36% | 12% of 2455 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1795 | 1773 | -11% | -50% | 1670 | -22% | -61% | 1188 | -34% | -64% | 15% of 1774 | +123% |
| yes | 1735 | 1715 | -6% | -0% | 1615 | -10% | -2% | 1428 | -10% | -2% | 11% of 1718 | +56454% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1824 | 1796 | -9% | -46% | 1685 | -21% | -59% | 1198 | -32% | -62% | 17% of 1800 | +121% |
| yes | 1706 | 1692 | -8% | -0% | 1600 | -12% | -2% | 1418 | -12% | -2% | 9% of 1692 | +56983% |
