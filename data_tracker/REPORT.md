# Coin tracker

Updated 2026-12-03 08:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3529 (each once, at first sight)
- Scam filter: 2480 pass, 1049 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 503 | 493 | -4% | -29% | 452 | -44% | -59% | 316 | -46% | -68% | 33% of 497 | +88% |
| jup_trend | 1706 | 1691 | -8% | -0% | 1599 | -12% | -2% | 1418 | -12% | -2% | 9% of 1691 | +57019% |
| soltracker | 1430 | 1412 | -9% | -50% | 1328 | -16% | -60% | 956 | -30% | -62% | 12% of 1412 | +133% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3529 | 3486 | -8% | -6% | 3277 | -16% | -24% | 2616 | -21% | -25% | 13% of 3490 | +27884% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1049 | 1035 | +0% | -1% | 976 | -22% | -6% | 797 | -19% | -7% | 15% of 1035 | +93441% |
| pass | 2480 | 2451 | -12% | -10% | 2301 | -14% | -33% | 1819 | -22% | -36% | 12% of 2455 | +77% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1794 | 1773 | -11% | -50% | 1665 | -22% | -61% | 1188 | -34% | -64% | 15% of 1774 | +122% |
| yes | 1735 | 1713 | -6% | -0% | 1612 | -10% | -2% | 1428 | -10% | -2% | 11% of 1716 | +56559% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1823 | 1795 | -9% | -46% | 1678 | -21% | -58% | 1198 | -32% | -62% | 17% of 1799 | +121% |
| yes | 1706 | 1691 | -8% | -0% | 1599 | -12% | -2% | 1418 | -12% | -2% | 9% of 1691 | +57019% |
