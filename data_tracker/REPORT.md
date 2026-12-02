# Coin tracker

Updated 2026-12-02 17:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2912 (each once, at first sight)
- Scam filter: 2027 pass, 885 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 378 | 364 | -17% | -31% | 324 | -42% | -55% | 225 | -51% | -67% | 33% of 368 | +61% |
| jup_trend | 1490 | 1482 | -8% | -0% | 1437 | -10% | -2% | 1189 | -10% | -1% | 7% of 1482 | +63440% |
| soltracker | 1133 | 1105 | -14% | -47% | 1002 | -7% | -58% | 729 | -39% | -62% | 12% of 1105 | +132% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2912 | 2864 | -10% | -3% | 2687 | -11% | -13% | 2086 | -23% | -18% | 12% of 2868 | +33983% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 885 | 876 | -4% | -1% | 818 | -17% | -3% | 668 | -19% | -4% | 15% of 876 | +111464% |
| pass | 2027 | 1988 | -13% | -7% | 1869 | -9% | -20% | 1418 | -26% | -29% | 11% of 1992 | +71% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1409 | 1372 | -16% | -48% | 1242 | -15% | -60% | 895 | -43% | -64% | 14% of 1373 | +119% |
| yes | 1503 | 1492 | -5% | -0% | 1445 | -8% | -1% | 1191 | -9% | -1% | 9% of 1495 | +63089% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1422 | 1382 | -13% | -44% | 1250 | -13% | -57% | 897 | -41% | -62% | 16% of 1386 | +119% |
| yes | 1490 | 1482 | -8% | -0% | 1437 | -10% | -2% | 1189 | -10% | -1% | 7% of 1482 | +63440% |
