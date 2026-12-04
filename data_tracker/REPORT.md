# Coin tracker

Updated 2026-12-04 15:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4604 (each once, at first sight)
- Scam filter: 3303 pass, 1301 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 765 | 744 | -5% | -9% | 702 | -33% | -38% | 576 | -49% | -68% | 34% of 748 | +73% |
| jup_trend | 1944 | 1935 | -10% | -1% | 1918 | -14% | -3% | 1754 | -16% | -4% | 10% of 1935 | +47543% |
| soltracker | 2020 | 2002 | -11% | -50% | 1925 | -20% | -60% | 1549 | -38% | -64% | 13% of 2003 | +132% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4604 | 4559 | -10% | -7% | 4425 | -18% | -31% | 3765 | -29% | -45% | 15% of 4564 | +20673% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1301 | 1287 | -3% | -1% | 1254 | -26% | -10% | 1121 | -28% | -21% | 16% of 1287 | +72742% |
| pass | 3303 | 3272 | -13% | -12% | 3171 | -15% | -38% | 2644 | -29% | -50% | 14% of 3277 | +82% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2554 | 2525 | -12% | -48% | 2420 | -23% | -60% | 1961 | -41% | -65% | 15% of 2527 | +119% |
| yes | 2050 | 2034 | -7% | -0% | 2005 | -12% | -2% | 1804 | -15% | -4% | 14% of 2037 | +45482% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2646 | 2610 | -10% | -42% | 2493 | -21% | -57% | 2011 | -40% | -63% | 18% of 2615 | +117% |
| yes | 1944 | 1935 | -10% | -1% | 1918 | -14% | -3% | 1754 | -16% | -4% | 10% of 1935 | +47543% |
