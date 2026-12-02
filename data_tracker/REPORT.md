# Coin tracker

Updated 2026-12-02 17:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2911 (each once, at first sight)
- Scam filter: 2027 pass, 884 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 377 | 364 | -17% | -31% | 324 | -42% | -55% | 225 | -51% | -67% | 33% of 368 | +61% |
| jup_trend | 1490 | 1482 | -8% | -0% | 1436 | -10% | -2% | 1187 | -10% | -1% | 7% of 1482 | +63484% |
| soltracker | 1133 | 1105 | -14% | -47% | 1002 | -7% | -58% | 729 | -39% | -62% | 12% of 1105 | +132% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2911 | 2864 | -10% | -3% | 2686 | -11% | -13% | 2084 | -23% | -18% | 12% of 2868 | +33995% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 884 | 876 | -4% | -1% | 818 | -17% | -3% | 667 | -19% | -4% | 15% of 876 | +111464% |
| pass | 2027 | 1988 | -13% | -7% | 1868 | -9% | -20% | 1417 | -26% | -29% | 11% of 1992 | +72% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1408 | 1372 | -16% | -48% | 1242 | -15% | -60% | 895 | -43% | -64% | 14% of 1373 | +119% |
| yes | 1503 | 1492 | -5% | -0% | 1444 | -8% | -1% | 1189 | -9% | -1% | 9% of 1495 | +63132% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1421 | 1382 | -13% | -44% | 1250 | -13% | -57% | 897 | -41% | -62% | 16% of 1386 | +119% |
| yes | 1490 | 1482 | -8% | -0% | 1436 | -10% | -2% | 1187 | -10% | -1% | 7% of 1482 | +63484% |
