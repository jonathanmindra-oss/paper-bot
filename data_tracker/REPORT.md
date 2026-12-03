# Coin tracker

Updated 2026-12-03 09:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3548 (each once, at first sight)
- Scam filter: 2492 pass, 1056 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 509 | 499 | -4% | -28% | 457 | -44% | -60% | 318 | -46% | -68% | 32% of 503 | +88% |
| jup_trend | 1709 | 1701 | -8% | -0% | 1606 | -12% | -2% | 1421 | -12% | -2% | 9% of 1701 | +56770% |
| soltracker | 1440 | 1423 | -9% | -50% | 1343 | -14% | -60% | 963 | -30% | -62% | 12% of 1423 | +135% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3548 | 3513 | -9% | -6% | 3302 | -16% | -24% | 2627 | -21% | -25% | 13% of 3517 | +27675% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1056 | 1045 | +0% | -1% | 978 | -22% | -6% | 799 | -19% | -7% | 15% of 1045 | +93250% |
| pass | 2492 | 2468 | -12% | -10% | 2324 | -13% | -34% | 1828 | -22% | -36% | 12% of 2472 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1807 | 1786 | -11% | -50% | 1683 | -21% | -61% | 1197 | -34% | -64% | 15% of 1787 | +125% |
| yes | 1741 | 1727 | -6% | -0% | 1619 | -10% | -2% | 1430 | -10% | -2% | 11% of 1730 | +56314% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1839 | 1812 | -9% | -46% | 1696 | -19% | -58% | 1206 | -32% | -62% | 17% of 1816 | +124% |
| yes | 1709 | 1701 | -8% | -0% | 1606 | -12% | -2% | 1421 | -12% | -2% | 9% of 1701 | +56770% |
