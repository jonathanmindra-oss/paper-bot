# Coin tracker

Updated 2026-12-07 23:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6890 (each once, at first sight)
- Scam filter: 5028 pass, 1862 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1128 | -41% | -51% | 36% of 1242 | +63% |
| jup_trend | 2514 | 2500 | -11% | -1% | 2463 | -17% | -4% | 2353 | -19% | -7% | 13% of 2500 | +37037% |
| soltracker | 3305 | 3279 | -15% | -48% | 3185 | -29% | -60% | 2940 | -40% | -64% | 15% of 3282 | +113% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6890 | 6848 | -13% | -14% | 6719 | -24% | -42% | 6258 | -31% | -52% | 18% of 6855 | +13635% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1862 | 1851 | -5% | -2% | 1826 | -31% | -27% | 1736 | -33% | -43% | 20% of 1852 | +49957% |
| pass | 5028 | 4997 | -15% | -20% | 4893 | -21% | -45% | 4522 | -31% | -53% | 17% of 5003 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4234 | 4204 | -16% | -46% | 4096 | -29% | -59% | 3759 | -39% | -64% | 17% of 4208 | +103% |
| yes | 2656 | 2644 | -7% | -0% | 2623 | -16% | -3% | 2499 | -19% | -7% | 19% of 2647 | +34778% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4362 | 4334 | -14% | -38% | 4242 | -28% | -56% | 3891 | -39% | -61% | 20% of 4341 | +99% |
| yes | 2514 | 2500 | -11% | -1% | 2463 | -17% | -4% | 2353 | -19% | -7% | 13% of 2500 | +37037% |
