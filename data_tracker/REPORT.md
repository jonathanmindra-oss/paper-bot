# Coin tracker

Updated 2026-12-02 03:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2500 (each once, at first sight)
- Scam filter: 1738 pass, 762 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 294 | 287 | -21% | -28% | 263 | -41% | -51% | 140 | -50% | -68% | 30% of 289 | +62% |
| jup_trend | 1370 | 1357 | -7% | -0% | 1254 | -12% | -1% | 992 | -8% | -0% | 6% of 1357 | +72685% |
| soltracker | 908 | 892 | -16% | -47% | 807 | -35% | -59% | 536 | -40% | -61% | 12% of 892 | +71% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2500 | 2464 | -11% | -3% | 2261 | -22% | -10% | 1633 | -21% | -11% | 10% of 2466 | +40344% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 762 | 753 | -2% | -0% | 709 | -15% | -2% | 542 | -16% | -2% | 13% of 753 | +128573% |
| pass | 1738 | 1711 | -15% | -6% | 1552 | -25% | -18% | 1091 | -24% | -21% | 9% of 1713 | +38% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1129 | 1108 | -19% | -49% | 1004 | -37% | -60% | 637 | -43% | -63% | 14% of 1109 | +71% |
| yes | 1371 | 1356 | -5% | -0% | 1257 | -10% | -1% | 996 | -7% | -0% | 7% of 1357 | +72511% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1130 | 1107 | -16% | -44% | 1007 | -35% | -58% | 641 | -41% | -62% | 16% of 1109 | +70% |
| yes | 1370 | 1357 | -7% | -0% | 1254 | -12% | -1% | 992 | -8% | -0% | 6% of 1357 | +72685% |
