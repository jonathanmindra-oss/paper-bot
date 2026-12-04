# Coin tracker

Updated 2026-12-04 00:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4157 (each once, at first sight)
- Scam filter: 2955 pass, 1202 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 641 | 626 | -5% | -18% | 596 | -38% | -52% | 436 | -50% | -70% | 34% of 630 | +83% |
| jup_trend | 1856 | 1844 | -9% | -0% | 1791 | -12% | -2% | 1587 | -15% | -4% | 9% of 1844 | +50912% |
| soltracker | 1777 | 1751 | -11% | -51% | 1628 | -20% | -60% | 1297 | -35% | -63% | 12% of 1752 | +127% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4157 | 4104 | -10% | -7% | 3901 | -18% | -29% | 3220 | -27% | -41% | 14% of 4109 | +23437% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1202 | 1189 | -3% | -1% | 1147 | -25% | -9% | 961 | -25% | -15% | 15% of 1189 | +79521% |
| pass | 2955 | 2915 | -12% | -11% | 2754 | -15% | -36% | 2259 | -27% | -47% | 13% of 2920 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2232 | 2200 | -12% | -50% | 2051 | -24% | -60% | 1621 | -39% | -65% | 15% of 2202 | +117% |
| yes | 1925 | 1904 | -6% | -0% | 1850 | -11% | -2% | 1599 | -14% | -3% | 12% of 1907 | +49290% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2287 | 2246 | -10% | -45% | 2096 | -23% | -58% | 1633 | -37% | -63% | 17% of 2251 | +116% |
| yes | 1856 | 1844 | -9% | -0% | 1791 | -12% | -2% | 1587 | -15% | -4% | 9% of 1844 | +50912% |
