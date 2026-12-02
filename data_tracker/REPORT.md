# Coin tracker

Updated 2026-12-02 16:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2906 (each once, at first sight)
- Scam filter: 2023 pass, 883 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 374 | 361 | -17% | -29% | 323 | -42% | -55% | 224 | -50% | -67% | 32% of 365 | +61% |
| jup_trend | 1488 | 1478 | -8% | -0% | 1435 | -10% | -2% | 1180 | -10% | -1% | 8% of 1478 | +63528% |
| soltracker | 1133 | 1105 | -14% | -47% | 1002 | -7% | -58% | 715 | -39% | -62% | 12% of 1105 | +132% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2906 | 2857 | -10% | -3% | 2684 | -11% | -13% | 2062 | -23% | -18% | 12% of 2861 | +34021% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 883 | 874 | -4% | -1% | 818 | -17% | -3% | 661 | -19% | -4% | 14% of 874 | +111464% |
| pass | 2023 | 1983 | -13% | -7% | 1866 | -9% | -20% | 1401 | -25% | -29% | 11% of 1987 | +72% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1405 | 1371 | -16% | -48% | 1242 | -15% | -60% | 880 | -43% | -64% | 14% of 1372 | +119% |
| yes | 1501 | 1486 | -5% | -0% | 1442 | -8% | -1% | 1182 | -9% | -1% | 9% of 1489 | +63220% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1418 | 1379 | -13% | -44% | 1249 | -13% | -57% | 882 | -40% | -62% | 16% of 1383 | +119% |
| yes | 1488 | 1478 | -8% | -0% | 1435 | -10% | -2% | 1180 | -10% | -1% | 8% of 1478 | +63528% |
