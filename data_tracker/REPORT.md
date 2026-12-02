# Coin tracker

Updated 2026-12-02 00:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2379 (each once, at first sight)
- Scam filter: 1647 pass, 732 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 276 | 272 | -20% | -25% | 233 | -42% | -51% | 130 | -49% | -68% | 28% of 274 | +59% |
| jup_trend | 1324 | 1299 | -7% | -0% | 1207 | -11% | -1% | 934 | -7% | -0% | 6% of 1299 | +75514% |
| soltracker | 845 | 828 | -20% | -46% | 750 | -34% | -59% | 477 | -38% | -61% | 11% of 828 | +71% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2379 | 2334 | -13% | -2% | 2131 | -21% | -8% | 1506 | -20% | -9% | 10% of 2336 | +42802% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 732 | 722 | -5% | -0% | 680 | -15% | -2% | 505 | -14% | -2% | 12% of 722 | +134054% |
| pass | 1647 | 1612 | -16% | -6% | 1451 | -24% | -15% | 1001 | -22% | -18% | 9% of 1614 | +37% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1054 | 1035 | -22% | -48% | 924 | -37% | -60% | 567 | -41% | -63% | 14% of 1036 | +71% |
| yes | 1325 | 1299 | -5% | -0% | 1207 | -9% | -1% | 939 | -6% | -0% | 7% of 1300 | +75513% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1055 | 1035 | -19% | -43% | 924 | -35% | -58% | 572 | -39% | -61% | 15% of 1037 | +69% |
| yes | 1324 | 1299 | -7% | -0% | 1207 | -11% | -1% | 934 | -7% | -0% | 6% of 1299 | +75514% |
