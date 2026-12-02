# Coin tracker

Updated 2026-12-02 17:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2920 (each once, at first sight)
- Scam filter: 2033 pass, 887 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 379 | 365 | -3% | -30% | 324 | -42% | -55% | 225 | -51% | -67% | 33% of 369 | +61% |
| jup_trend | 1490 | 1484 | -8% | -0% | 1437 | -10% | -2% | 1191 | -10% | -1% | 8% of 1484 | +63440% |
| soltracker | 1140 | 1119 | -9% | -47% | 1002 | -7% | -58% | 729 | -39% | -62% | 12% of 1119 | +132% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2920 | 2880 | -9% | -3% | 2687 | -11% | -13% | 2088 | -23% | -18% | 12% of 2884 | +33983% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 887 | 879 | +2% | -1% | 818 | -17% | -3% | 668 | -19% | -4% | 15% of 879 | +111464% |
| pass | 2033 | 2001 | -13% | -7% | 1869 | -9% | -20% | 1420 | -26% | -29% | 11% of 2005 | +71% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1416 | 1386 | -12% | -48% | 1242 | -15% | -60% | 896 | -43% | -64% | 14% of 1387 | +119% |
| yes | 1504 | 1494 | -5% | -0% | 1445 | -8% | -1% | 1192 | -9% | -1% | 10% of 1497 | +63089% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1430 | 1396 | -10% | -44% | 1250 | -13% | -57% | 897 | -41% | -62% | 16% of 1400 | +119% |
| yes | 1490 | 1484 | -8% | -0% | 1437 | -10% | -2% | 1191 | -10% | -1% | 8% of 1484 | +63440% |
