# Coin tracker

Updated 2026-12-04 11:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4480 (each once, at first sight)
- Scam filter: 3212 pass, 1268 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 718 | 703 | -4% | -10% | 666 | -35% | -43% | 526 | -50% | -69% | 34% of 707 | +76% |
| jup_trend | 1924 | 1921 | -10% | -1% | 1900 | -13% | -3% | 1727 | -16% | -4% | 9% of 1921 | +47994% |
| soltracker | 1958 | 1945 | -11% | -50% | 1867 | -19% | -60% | 1466 | -37% | -63% | 13% of 1946 | +132% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4480 | 4449 | -10% | -7% | 4313 | -18% | -31% | 3608 | -28% | -43% | 14% of 4454 | +21208% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1268 | 1261 | -3% | -1% | 1233 | -25% | -9% | 1072 | -27% | -18% | 16% of 1261 | +73978% |
| pass | 3212 | 3188 | -12% | -12% | 3080 | -15% | -38% | 2536 | -29% | -49% | 14% of 3193 | +84% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2462 | 2442 | -12% | -49% | 2341 | -23% | -60% | 1847 | -41% | -65% | 15% of 2444 | +120% |
| yes | 2018 | 2007 | -7% | -0% | 1972 | -11% | -2% | 1761 | -15% | -4% | 13% of 2010 | +46242% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2542 | 2514 | -10% | -43% | 2399 | -21% | -57% | 1881 | -39% | -63% | 18% of 2519 | +118% |
| yes | 1924 | 1921 | -10% | -1% | 1900 | -13% | -3% | 1727 | -16% | -4% | 9% of 1921 | +47994% |
