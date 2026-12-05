# Coin tracker

Updated 2026-12-05 18:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5464 (each once, at first sight)
- Scam filter: 3953 pass, 1511 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 917 | 896 | -7% | -7% | 873 | -31% | -28% | 796 | -41% | -52% | 34% of 900 | +65% |
| jup_trend | 2182 | 2177 | -10% | -1% | 2132 | -16% | -3% | 1973 | -19% | -6% | 11% of 2177 | +42775% |
| soltracker | 2501 | 2473 | -14% | -50% | 2404 | -24% | -59% | 2106 | -37% | -64% | 14% of 2476 | +121% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5464 | 5412 | -12% | -9% | 5277 | -21% | -35% | 4747 | -29% | -50% | 16% of 5419 | +17338% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1511 | 1500 | -5% | -2% | 1453 | -28% | -15% | 1335 | -30% | -31% | 17% of 1501 | +62744% |
| pass | 3953 | 3912 | -14% | -15% | 3824 | -18% | -41% | 3412 | -29% | -52% | 15% of 3918 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3154 | 3112 | -15% | -48% | 3026 | -27% | -59% | 2664 | -39% | -64% | 16% of 3116 | +109% |
| yes | 2310 | 2300 | -7% | -0% | 2251 | -13% | -3% | 2083 | -17% | -6% | 15% of 2303 | +40515% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3268 | 3221 | -13% | -40% | 3131 | -25% | -56% | 2760 | -37% | -62% | 19% of 3228 | +106% |
| yes | 2182 | 2177 | -10% | -1% | 2132 | -16% | -3% | 1973 | -19% | -6% | 11% of 2177 | +42775% |
