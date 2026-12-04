# Coin tracker

Updated 2026-12-04 01:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4172 (each once, at first sight)
- Scam filter: 2967 pass, 1205 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 643 | 633 | -5% | -18% | 601 | -38% | -51% | 441 | -50% | -70% | 34% of 637 | +83% |
| jup_trend | 1860 | 1853 | -9% | -0% | 1798 | -12% | -2% | 1592 | -16% | -4% | 9% of 1853 | +50714% |
| soltracker | 1786 | 1762 | -11% | -51% | 1643 | -20% | -60% | 1308 | -35% | -63% | 12% of 1763 | +126% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4172 | 4131 | -10% | -7% | 3928 | -18% | -29% | 3239 | -27% | -41% | 14% of 4136 | +23276% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1205 | 1197 | -2% | -1% | 1151 | -25% | -9% | 965 | -25% | -15% | 16% of 1197 | +79245% |
| pass | 2967 | 2934 | -13% | -11% | 2777 | -15% | -36% | 2274 | -27% | -47% | 13% of 2939 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2242 | 2217 | -12% | -50% | 2070 | -25% | -60% | 1635 | -39% | -65% | 15% of 2219 | +116% |
| yes | 1930 | 1914 | -6% | -0% | 1858 | -11% | -2% | 1604 | -14% | -3% | 12% of 1917 | +49078% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2298 | 2264 | -10% | -45% | 2116 | -23% | -58% | 1647 | -37% | -63% | 18% of 2269 | +115% |
| yes | 1860 | 1853 | -9% | -0% | 1798 | -12% | -2% | 1592 | -16% | -4% | 9% of 1853 | +50714% |
