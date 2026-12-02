# Coin tracker

Updated 2026-12-02 03:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2511 (each once, at first sight)
- Scam filter: 1746 pass, 765 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 298 | 288 | -21% | -29% | 266 | -41% | -52% | 143 | -50% | -68% | 30% of 290 | +61% |
| jup_trend | 1377 | 1359 | -7% | -0% | 1257 | -12% | -1% | 994 | -8% | -0% | 6% of 1359 | +72512% |
| soltracker | 908 | 892 | -16% | -47% | 807 | -35% | -59% | 536 | -40% | -61% | 12% of 892 | +71% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2511 | 2467 | -11% | -3% | 2267 | -22% | -10% | 1638 | -21% | -11% | 10% of 2469 | +40237% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 765 | 753 | -2% | -0% | 710 | -15% | -2% | 542 | -16% | -2% | 13% of 753 | +128392% |
| pass | 1746 | 1714 | -15% | -6% | 1557 | -25% | -18% | 1096 | -24% | -21% | 9% of 1716 | +38% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1132 | 1109 | -19% | -49% | 1005 | -37% | -60% | 641 | -43% | -63% | 14% of 1110 | +71% |
| yes | 1379 | 1358 | -5% | -0% | 1262 | -10% | -1% | 997 | -7% | -0% | 8% of 1359 | +72224% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1134 | 1108 | -16% | -44% | 1010 | -35% | -58% | 644 | -41% | -62% | 15% of 1110 | +69% |
| yes | 1377 | 1359 | -7% | -0% | 1257 | -12% | -1% | 994 | -8% | -0% | 6% of 1359 | +72512% |
