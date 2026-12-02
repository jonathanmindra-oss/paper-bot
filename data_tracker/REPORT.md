# Coin tracker

Updated 2026-12-02 17:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2920 (each once, at first sight)
- Scam filter: 2033 pass, 887 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 379 | 365 | -3% | -30% | 326 | -42% | -54% | 225 | -51% | -67% | 33% of 369 | +61% |
| jup_trend | 1490 | 1485 | -8% | -0% | 1438 | -10% | -2% | 1193 | -11% | -1% | 8% of 1485 | +63396% |
| soltracker | 1140 | 1119 | -9% | -47% | 1011 | -7% | -58% | 729 | -39% | -62% | 12% of 1119 | +132% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2920 | 2881 | -9% | -3% | 2698 | -11% | -13% | 2090 | -23% | -18% | 12% of 2885 | +33844% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 887 | 879 | +2% | -1% | 822 | -17% | -3% | 669 | -19% | -4% | 15% of 879 | +110923% |
| pass | 2033 | 2002 | -13% | -7% | 1876 | -9% | -21% | 1421 | -26% | -29% | 11% of 2006 | +71% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1416 | 1386 | -12% | -48% | 1253 | -15% | -60% | 897 | -43% | -64% | 14% of 1387 | +119% |
| yes | 1504 | 1495 | -5% | -0% | 1445 | -8% | -1% | 1193 | -9% | -1% | 10% of 1498 | +63089% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1430 | 1396 | -10% | -44% | 1260 | -13% | -57% | 897 | -41% | -62% | 16% of 1400 | +118% |
| yes | 1490 | 1485 | -8% | -0% | 1438 | -10% | -2% | 1193 | -11% | -1% | 8% of 1485 | +63396% |
