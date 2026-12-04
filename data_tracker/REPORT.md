# Coin tracker

Updated 2026-12-04 21:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4848 (each once, at first sight)
- Scam filter: 3493 pass, 1355 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 813 | 806 | -6% | -9% | 757 | -33% | -36% | 614 | -47% | -65% | 34% of 810 | +72% |
| jup_trend | 1996 | 1989 | -10% | -1% | 1944 | -14% | -3% | 1822 | -17% | -4% | 10% of 1989 | +46908% |
| soltracker | 2168 | 2142 | -12% | -50% | 2020 | -21% | -59% | 1691 | -39% | -63% | 13% of 2145 | +129% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4848 | 4808 | -11% | -8% | 4596 | -19% | -32% | 4012 | -29% | -47% | 15% of 4815 | +19906% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1355 | 1348 | -5% | -2% | 1299 | -26% | -11% | 1170 | -28% | -22% | 17% of 1349 | +70225% |
| pass | 3493 | 3460 | -13% | -13% | 3297 | -16% | -38% | 2842 | -30% | -51% | 14% of 3466 | +81% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2740 | 2712 | -13% | -48% | 2552 | -24% | -59% | 2128 | -41% | -64% | 15% of 2716 | +117% |
| yes | 2108 | 2096 | -7% | -0% | 2044 | -12% | -2% | 1884 | -16% | -4% | 14% of 2099 | +44614% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 2838 | 2805 | -11% | -40% | 2638 | -22% | -56% | 2176 | -40% | -63% | 18% of 2812 | +114% |
| yes | 1996 | 1989 | -10% | -1% | 1944 | -14% | -3% | 1822 | -17% | -4% | 10% of 1989 | +46908% |
