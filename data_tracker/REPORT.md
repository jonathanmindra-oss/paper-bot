# Coin tracker

Updated 2026-12-02 00:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2366 (each once, at first sight)
- Scam filter: 1636 pass, 730 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 276 | 270 | -20% | -25% | 231 | -42% | -51% | 130 | -49% | -68% | 28% of 272 | +59% |
| jup_trend | 1322 | 1286 | -7% | -0% | 1202 | -11% | -1% | 930 | -7% | -0% | 6% of 1286 | +75829% |
| soltracker | 833 | 820 | -20% | -46% | 740 | -37% | -59% | 477 | -38% | -61% | 12% of 820 | +67% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2366 | 2311 | -12% | -2% | 2114 | -22% | -8% | 1502 | -19% | -9% | 10% of 2313 | +43144% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 730 | 721 | -5% | -0% | 676 | -15% | -2% | 505 | -14% | -2% | 12% of 721 | +134847% |
| pass | 1636 | 1590 | -16% | -6% | 1438 | -25% | -15% | 997 | -22% | -18% | 9% of 1592 | +35% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1043 | 1024 | -22% | -47% | 912 | -39% | -60% | 567 | -41% | -63% | 14% of 1025 | +68% |
| yes | 1323 | 1287 | -5% | -0% | 1202 | -9% | -1% | 935 | -6% | -0% | 7% of 1288 | +75827% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1044 | 1025 | -19% | -43% | 912 | -36% | -58% | 572 | -39% | -61% | 15% of 1027 | +66% |
| yes | 1322 | 1286 | -7% | -0% | 1202 | -11% | -1% | 930 | -7% | -0% | 6% of 1286 | +75829% |
