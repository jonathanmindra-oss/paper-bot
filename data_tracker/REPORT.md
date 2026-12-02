# Coin tracker

Updated 2026-12-02 03:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2483 (each once, at first sight)
- Scam filter: 1725 pass, 758 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 294 | 285 | -21% | -27% | 259 | -41% | -51% | 140 | -50% | -68% | 30% of 287 | +62% |
| jup_trend | 1361 | 1354 | -7% | -0% | 1251 | -12% | -1% | 988 | -8% | -0% | 6% of 1354 | +72859% |
| soltracker | 900 | 882 | -16% | -46% | 796 | -34% | -59% | 530 | -40% | -61% | 12% of 882 | +72% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2483 | 2451 | -11% | -3% | 2243 | -22% | -9% | 1623 | -21% | -11% | 10% of 2453 | +40667% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 758 | 749 | -2% | -0% | 706 | -15% | -2% | 540 | -16% | -2% | 13% of 749 | +129120% |
| pass | 1725 | 1702 | -15% | -6% | 1537 | -25% | -17% | 1083 | -24% | -20% | 9% of 1704 | +38% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1121 | 1098 | -19% | -48% | 990 | -37% | -60% | 631 | -43% | -63% | 14% of 1099 | +71% |
| yes | 1362 | 1353 | -5% | -0% | 1253 | -10% | -1% | 992 | -7% | -0% | 7% of 1354 | +72742% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1122 | 1097 | -16% | -44% | 992 | -34% | -58% | 635 | -41% | -62% | 16% of 1099 | +70% |
| yes | 1361 | 1354 | -7% | -0% | 1251 | -12% | -1% | 988 | -8% | -0% | 6% of 1354 | +72859% |
