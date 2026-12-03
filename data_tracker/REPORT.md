# Coin tracker

Updated 2026-12-03 09:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3550 (each once, at first sight)
- Scam filter: 2494 pass, 1056 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 510 | 499 | -4% | -28% | 457 | -44% | -60% | 318 | -46% | -68% | 32% of 503 | +88% |
| jup_trend | 1710 | 1702 | -8% | -0% | 1606 | -12% | -2% | 1421 | -12% | -2% | 9% of 1702 | +56770% |
| soltracker | 1440 | 1430 | -10% | -50% | 1343 | -14% | -60% | 972 | -30% | -62% | 12% of 1430 | +135% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3550 | 3521 | -9% | -6% | 3302 | -16% | -24% | 2636 | -21% | -26% | 13% of 3525 | +27675% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1056 | 1049 | -0% | -1% | 978 | -22% | -6% | 801 | -19% | -7% | 15% of 1049 | +93250% |
| pass | 2494 | 2472 | -12% | -10% | 2324 | -13% | -34% | 1835 | -22% | -37% | 12% of 2476 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1808 | 1793 | -11% | -50% | 1683 | -21% | -61% | 1206 | -35% | -64% | 15% of 1794 | +125% |
| yes | 1742 | 1728 | -6% | -0% | 1619 | -10% | -2% | 1430 | -10% | -2% | 11% of 1731 | +56314% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1840 | 1819 | -9% | -46% | 1696 | -19% | -58% | 1215 | -32% | -62% | 17% of 1823 | +124% |
| yes | 1710 | 1702 | -8% | -0% | 1606 | -12% | -2% | 1421 | -12% | -2% | 9% of 1702 | +56770% |
