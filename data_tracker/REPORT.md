# Coin tracker

Updated 2026-12-02 01:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2427 (each once, at first sight)
- Scam filter: 1683 pass, 744 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 281 | 274 | -20% | -25% | 244 | -41% | -50% | 136 | -51% | -68% | 29% of 276 | +57% |
| jup_trend | 1341 | 1325 | -7% | -0% | 1225 | -11% | -1% | 968 | -8% | -0% | 6% of 1325 | +74405% |
| soltracker | 873 | 845 | -15% | -46% | 764 | -34% | -59% | 495 | -39% | -61% | 11% of 845 | +71% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2427 | 2378 | -11% | -2% | 2174 | -22% | -9% | 1564 | -20% | -10% | 10% of 2380 | +41956% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 744 | 732 | -1% | -0% | 690 | -16% | -2% | 523 | -15% | -2% | 12% of 732 | +132111% |
| pass | 1683 | 1646 | -15% | -6% | 1484 | -24% | -15% | 1041 | -23% | -19% | 9% of 1648 | +37% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1083 | 1053 | -18% | -48% | 949 | -37% | -60% | 590 | -42% | -63% | 14% of 1054 | +70% |
| yes | 1344 | 1325 | -4% | -0% | 1225 | -9% | -1% | 974 | -7% | -0% | 7% of 1326 | +74404% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1086 | 1053 | -15% | -43% | 949 | -35% | -58% | 596 | -40% | -62% | 15% of 1055 | +69% |
| yes | 1341 | 1325 | -7% | -0% | 1225 | -11% | -1% | 968 | -8% | -0% | 6% of 1325 | +74405% |
