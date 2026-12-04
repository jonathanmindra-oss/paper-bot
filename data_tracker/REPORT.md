# Coin tracker

Updated 2026-12-04 01:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4177 (each once, at first sight)
- Scam filter: 2972 pass, 1205 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 646 | 635 | -5% | -18% | 601 | -38% | -51% | 441 | -50% | -70% | 34% of 639 | +83% |
| jup_trend | 1862 | 1855 | -9% | -0% | 1800 | -12% | -2% | 1594 | -16% | -4% | 9% of 1855 | +50657% |
| soltracker | 1786 | 1776 | -11% | -51% | 1643 | -20% | -60% | 1308 | -35% | -63% | 12% of 1777 | +126% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4177 | 4149 | -10% | -7% | 3930 | -18% | -29% | 3241 | -27% | -41% | 14% of 4154 | +23264% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1205 | 1201 | -3% | -1% | 1151 | -25% | -9% | 966 | -25% | -15% | 16% of 1201 | +79245% |
| pass | 2972 | 2948 | -13% | -12% | 2779 | -15% | -36% | 2275 | -27% | -47% | 13% of 2953 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2244 | 2230 | -12% | -50% | 2070 | -25% | -60% | 1636 | -39% | -65% | 15% of 2232 | +116% |
| yes | 1933 | 1919 | -7% | -0% | 1860 | -11% | -2% | 1605 | -14% | -3% | 12% of 1922 | +49025% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2301 | 2280 | -10% | -45% | 2116 | -23% | -58% | 1647 | -37% | -63% | 18% of 2285 | +115% |
| yes | 1862 | 1855 | -9% | -0% | 1800 | -12% | -2% | 1594 | -16% | -4% | 9% of 1855 | +50657% |
