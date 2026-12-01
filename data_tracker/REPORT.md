# Coin tracker

Updated 2026-12-01 23:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2361 (each once, at first sight)
- Scam filter: 1632 pass, 729 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 276 | 270 | -20% | -25% | 229 | -45% | -51% | 129 | -50% | -68% | 28% of 272 | +55% |
| jup_trend | 1317 | 1280 | -7% | -0% | 1199 | -11% | -1% | 929 | -7% | -0% | 6% of 1280 | +76018% |
| soltracker | 833 | 820 | -20% | -46% | 740 | -37% | -59% | 466 | -37% | -61% | 11% of 820 | +67% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2361 | 2305 | -12% | -2% | 2109 | -22% | -8% | 1489 | -19% | -9% | 10% of 2307 | +43246% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 729 | 720 | -5% | -0% | 674 | -16% | -2% | 501 | -14% | -1% | 12% of 720 | +135246% |
| pass | 1632 | 1585 | -16% | -6% | 1435 | -25% | -14% | 988 | -22% | -18% | 9% of 1587 | +35% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1043 | 1022 | -22% | -47% | 909 | -39% | -60% | 556 | -41% | -63% | 13% of 1023 | +67% |
| yes | 1318 | 1283 | -5% | -0% | 1200 | -9% | -1% | 933 | -6% | -0% | 7% of 1284 | +75953% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1044 | 1025 | -19% | -43% | 910 | -37% | -58% | 560 | -39% | -61% | 15% of 1027 | +65% |
| yes | 1317 | 1280 | -7% | -0% | 1199 | -11% | -1% | 929 | -7% | -0% | 6% of 1280 | +76018% |
