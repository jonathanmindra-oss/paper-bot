# Coin tracker

Updated 2026-12-08 05:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7001 (each once, at first sight)
- Scam filter: 5114 pass, 1887 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1155 | -40% | -49% | 36% of 1242 | +63% |
| jup_trend | 2545 | 2540 | -11% | -1% | 2503 | -17% | -4% | 2395 | -20% | -8% | 13% of 2540 | +36447% |
| soltracker | 3388 | 3370 | -15% | -48% | 3289 | -29% | -59% | 3038 | -40% | -64% | 15% of 3373 | +113% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7001 | 6975 | -13% | -15% | 6860 | -24% | -42% | 6425 | -32% | -52% | 18% of 6982 | +13357% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1887 | 1882 | -5% | -2% | 1854 | -31% | -27% | 1770 | -33% | -44% | 20% of 1883 | +49205% |
| pass | 5114 | 5093 | -16% | -21% | 5006 | -22% | -45% | 4655 | -31% | -54% | 17% of 5099 | +77% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4328 | 4308 | -16% | -46% | 4214 | -29% | -58% | 3878 | -40% | -64% | 17% of 4312 | +102% |
| yes | 2673 | 2667 | -7% | -0% | 2646 | -16% | -3% | 2547 | -20% | -7% | 19% of 2670 | +34477% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4442 | 4421 | -14% | -38% | 4343 | -28% | -55% | 4016 | -39% | -61% | 20% of 4428 | +99% |
| yes | 2545 | 2540 | -11% | -1% | 2503 | -17% | -4% | 2395 | -20% | -8% | 13% of 2540 | +36447% |
