# Coin tracker

Updated 2026-12-02 02:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2480 (each once, at first sight)
- Scam filter: 1724 pass, 756 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 291 | 283 | -21% | -26% | 258 | -41% | -52% | 140 | -50% | -68% | 29% of 285 | +62% |
| jup_trend | 1361 | 1349 | -7% | -0% | 1249 | -12% | -1% | 988 | -8% | -0% | 6% of 1349 | +72976% |
| soltracker | 900 | 882 | -16% | -46% | 796 | -34% | -59% | 530 | -40% | -61% | 12% of 882 | +72% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2480 | 2445 | -11% | -3% | 2240 | -22% | -9% | 1623 | -21% | -11% | 10% of 2447 | +40722% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 756 | 747 | -2% | -0% | 704 | -15% | -2% | 540 | -16% | -2% | 13% of 747 | +129487% |
| pass | 1724 | 1698 | -15% | -6% | 1536 | -25% | -17% | 1083 | -24% | -20% | 9% of 1700 | +38% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1119 | 1096 | -19% | -48% | 989 | -37% | -60% | 631 | -43% | -63% | 14% of 1097 | +72% |
| yes | 1361 | 1349 | -5% | -0% | 1251 | -10% | -1% | 992 | -7% | -0% | 7% of 1350 | +72858% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1119 | 1096 | -16% | -43% | 991 | -34% | -58% | 635 | -41% | -62% | 15% of 1098 | +70% |
| yes | 1361 | 1349 | -7% | -0% | 1249 | -12% | -1% | 988 | -8% | -0% | 6% of 1349 | +72976% |
