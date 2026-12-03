# Coin tracker

Updated 2026-12-03 13:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3692 (each once, at first sight)
- Scam filter: 2598 pass, 1094 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 554 | 536 | -4% | -27% | 493 | -44% | -60% | 342 | -47% | -68% | 32% of 540 | +89% |
| jup_trend | 1744 | 1734 | -8% | -0% | 1691 | -11% | -2% | 1451 | -13% | -2% | 9% of 1734 | +53919% |
| soltracker | 1508 | 1485 | -10% | -50% | 1412 | -16% | -59% | 1052 | -32% | -62% | 12% of 1485 | +136% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3692 | 3644 | -9% | -6% | 3486 | -16% | -24% | 2764 | -23% | -29% | 13% of 3648 | +26219% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1094 | 1082 | -0% | -1% | 1035 | -23% | -7% | 845 | -21% | -10% | 16% of 1082 | +88119% |
| pass | 2598 | 2562 | -12% | -10% | 2451 | -13% | -33% | 1919 | -23% | -40% | 12% of 2566 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1907 | 1874 | -11% | -50% | 1773 | -22% | -61% | 1302 | -36% | -64% | 15% of 1875 | +125% |
| yes | 1785 | 1770 | -6% | -0% | 1713 | -10% | -2% | 1462 | -11% | -2% | 11% of 1773 | +53227% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1948 | 1910 | -9% | -46% | 1795 | -21% | -58% | 1313 | -34% | -62% | 17% of 1914 | +124% |
| yes | 1744 | 1734 | -8% | -0% | 1691 | -11% | -2% | 1451 | -13% | -2% | 9% of 1734 | +53919% |
