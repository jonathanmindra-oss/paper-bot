# Coin tracker

Updated 2026-12-02 03:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2490 (each once, at first sight)
- Scam filter: 1732 pass, 758 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 294 | 286 | -21% | -28% | 263 | -41% | -51% | 140 | -50% | -68% | 30% of 288 | +62% |
| jup_trend | 1368 | 1355 | -7% | -0% | 1253 | -12% | -1% | 989 | -8% | -0% | 6% of 1355 | +72743% |
| soltracker | 900 | 882 | -16% | -46% | 796 | -34% | -59% | 536 | -40% | -61% | 12% of 882 | +72% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2490 | 2452 | -11% | -3% | 2249 | -22% | -9% | 1630 | -21% | -11% | 10% of 2454 | +40559% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 758 | 749 | -2% | -0% | 706 | -15% | -2% | 541 | -16% | -2% | 13% of 749 | +129120% |
| pass | 1732 | 1703 | -15% | -6% | 1543 | -25% | -17% | 1089 | -24% | -21% | 9% of 1705 | +38% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1121 | 1098 | -19% | -48% | 993 | -37% | -60% | 637 | -43% | -63% | 14% of 1099 | +71% |
| yes | 1369 | 1354 | -5% | -0% | 1256 | -10% | -1% | 993 | -7% | -0% | 7% of 1355 | +72568% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1122 | 1097 | -16% | -44% | 996 | -34% | -58% | 641 | -41% | -62% | 16% of 1099 | +70% |
| yes | 1368 | 1355 | -7% | -0% | 1253 | -12% | -1% | 989 | -8% | -0% | 6% of 1355 | +72743% |
