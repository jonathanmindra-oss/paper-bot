# Coin tracker

Updated 2026-12-02 16:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2889 (each once, at first sight)
- Scam filter: 2010 pass, 879 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 371 | 360 | -16% | -29% | 323 | -42% | -55% | 224 | -50% | -67% | 32% of 364 | +61% |
| jup_trend | 1487 | 1471 | -7% | -0% | 1434 | -10% | -2% | 1174 | -10% | -1% | 7% of 1471 | +63572% |
| soltracker | 1119 | 1095 | -13% | -47% | 988 | -6% | -58% | 715 | -39% | -62% | 12% of 1095 | +133% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2889 | 2839 | -10% | -3% | 2669 | -11% | -12% | 2056 | -23% | -18% | 12% of 2843 | +34211% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 879 | 869 | -4% | -1% | 809 | -16% | -3% | 660 | -19% | -4% | 14% of 869 | +112703% |
| pass | 2010 | 1970 | -13% | -7% | 1860 | -8% | -20% | 1396 | -25% | -29% | 10% of 1974 | +72% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1388 | 1359 | -15% | -48% | 1228 | -14% | -60% | 880 | -43% | -64% | 14% of 1360 | +119% |
| yes | 1501 | 1480 | -5% | -0% | 1441 | -8% | -1% | 1176 | -8% | -1% | 9% of 1483 | +63264% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1402 | 1368 | -13% | -44% | 1235 | -12% | -57% | 882 | -40% | -62% | 16% of 1372 | +119% |
| yes | 1487 | 1471 | -7% | -0% | 1434 | -10% | -2% | 1174 | -10% | -1% | 7% of 1471 | +63572% |
