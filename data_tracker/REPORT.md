# Coin tracker

Updated 2026-12-03 07:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3504 (each once, at first sight)
- Scam filter: 2464 pass, 1040 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 498 | 487 | -3% | -28% | 442 | -44% | -59% | 311 | -46% | -68% | 33% of 491 | +89% |
| jup_trend | 1693 | 1680 | -8% | -0% | 1595 | -12% | -2% | 1413 | -12% | -2% | 9% of 1680 | +57161% |
| soltracker | 1423 | 1406 | -9% | -50% | 1319 | -16% | -59% | 951 | -29% | -62% | 12% of 1406 | +132% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3504 | 3464 | -8% | -6% | 3254 | -16% | -23% | 2601 | -21% | -25% | 13% of 3468 | +28080% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1040 | 1026 | +1% | -1% | 969 | -22% | -6% | 792 | -19% | -7% | 15% of 1026 | +94114% |
| pass | 2464 | 2438 | -12% | -10% | 2285 | -14% | -33% | 1809 | -22% | -36% | 12% of 2442 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1785 | 1764 | -11% | -50% | 1648 | -22% | -61% | 1181 | -34% | -64% | 15% of 1765 | +122% |
| yes | 1719 | 1700 | -6% | -0% | 1606 | -10% | -2% | 1420 | -10% | -2% | 11% of 1703 | +56770% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1811 | 1784 | -8% | -46% | 1659 | -20% | -58% | 1188 | -32% | -62% | 17% of 1788 | +121% |
| yes | 1693 | 1680 | -8% | -0% | 1595 | -12% | -2% | 1413 | -12% | -2% | 9% of 1680 | +57161% |
