# Coin tracker

Updated 2026-12-03 20:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3997 (each once, at first sight)
- Scam filter: 2828 pass, 1169 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 613 | 602 | -5% | -20% | 571 | -39% | -55% | 392 | -50% | -70% | 33% of 606 | +86% |
| jup_trend | 1817 | 1806 | -9% | -0% | 1747 | -11% | -2% | 1527 | -14% | -3% | 9% of 1806 | +52192% |
| soltracker | 1682 | 1650 | -11% | -51% | 1528 | -18% | -59% | 1205 | -33% | -63% | 12% of 1650 | +130% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3997 | 3944 | -10% | -6% | 3732 | -17% | -26% | 3032 | -25% | -37% | 13% of 3948 | +24495% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1169 | 1155 | -2% | -1% | 1110 | -24% | -8% | 913 | -23% | -12% | 16% of 1155 | +82171% |
| pass | 2828 | 2789 | -13% | -11% | 2622 | -14% | -34% | 2119 | -25% | -45% | 12% of 2793 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2117 | 2079 | -13% | -50% | 1937 | -23% | -60% | 1498 | -37% | -64% | 15% of 2080 | +120% |
| yes | 1880 | 1865 | -6% | -0% | 1795 | -10% | -2% | 1534 | -13% | -3% | 12% of 1868 | +50798% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 0 | - | - | 0 | - | - | 0% of 14 | - |
| no | 2166 | 2124 | -10% | -46% | 1985 | -22% | -58% | 1505 | -35% | -63% | 17% of 2128 | +118% |
| yes | 1817 | 1806 | -9% | -0% | 1747 | -11% | -2% | 1527 | -14% | -3% | 9% of 1806 | +52192% |
