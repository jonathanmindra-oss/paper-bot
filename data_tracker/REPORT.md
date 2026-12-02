# Coin tracker

Updated 2026-12-02 17:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2909 (each once, at first sight)
- Scam filter: 2025 pass, 884 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 376 | 362 | -17% | -30% | 324 | -42% | -55% | 225 | -51% | -67% | 33% of 366 | +61% |
| jup_trend | 1489 | 1482 | -8% | -0% | 1435 | -10% | -2% | 1181 | -10% | -1% | 7% of 1482 | +63528% |
| soltracker | 1133 | 1105 | -14% | -47% | 1002 | -7% | -58% | 729 | -39% | -62% | 12% of 1105 | +132% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2909 | 2862 | -10% | -3% | 2685 | -11% | -13% | 2078 | -23% | -18% | 12% of 2866 | +34008% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 884 | 876 | -4% | -1% | 818 | -17% | -3% | 665 | -19% | -4% | 15% of 876 | +111464% |
| pass | 2025 | 1986 | -13% | -7% | 1867 | -9% | -20% | 1413 | -26% | -29% | 11% of 1990 | +72% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1407 | 1371 | -16% | -48% | 1242 | -15% | -60% | 894 | -43% | -64% | 14% of 1372 | +119% |
| yes | 1502 | 1491 | -5% | -0% | 1443 | -8% | -1% | 1184 | -9% | -1% | 9% of 1494 | +63176% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1420 | 1380 | -13% | -44% | 1250 | -13% | -57% | 897 | -41% | -62% | 16% of 1384 | +119% |
| yes | 1489 | 1482 | -8% | -0% | 1435 | -10% | -2% | 1181 | -10% | -1% | 7% of 1482 | +63528% |
