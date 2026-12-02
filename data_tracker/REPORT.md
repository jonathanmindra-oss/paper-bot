# Coin tracker

Updated 2026-12-02 16:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2905 (each once, at first sight)
- Scam filter: 2023 pass, 882 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 373 | 361 | -17% | -29% | 323 | -42% | -55% | 224 | -50% | -67% | 32% of 365 | +61% |
| jup_trend | 1488 | 1476 | -7% | -0% | 1434 | -10% | -2% | 1176 | -10% | -1% | 7% of 1476 | +63572% |
| soltracker | 1133 | 1105 | -14% | -47% | 1002 | -7% | -58% | 715 | -39% | -62% | 12% of 1105 | +132% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2905 | 2855 | -10% | -3% | 2683 | -11% | -13% | 2058 | -23% | -18% | 12% of 2859 | +34033% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 882 | 874 | -4% | -1% | 818 | -17% | -3% | 660 | -19% | -4% | 14% of 874 | +111464% |
| pass | 2023 | 1981 | -13% | -7% | 1865 | -9% | -20% | 1398 | -25% | -29% | 10% of 1985 | +72% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1404 | 1371 | -16% | -48% | 1242 | -15% | -60% | 880 | -43% | -64% | 14% of 1372 | +119% |
| yes | 1501 | 1484 | -5% | -0% | 1441 | -8% | -1% | 1178 | -9% | -1% | 9% of 1487 | +63264% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1417 | 1379 | -13% | -44% | 1249 | -13% | -57% | 882 | -40% | -62% | 16% of 1383 | +119% |
| yes | 1488 | 1476 | -7% | -0% | 1434 | -10% | -2% | 1176 | -10% | -1% | 7% of 1476 | +63572% |
