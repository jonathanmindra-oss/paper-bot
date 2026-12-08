# Coin tracker

Updated 2026-12-08 12:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7123 (each once, at first sight)
- Scam filter: 5212 pass, 1911 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2568 | 2566 | -12% | -1% | 2552 | -18% | -4% | 2420 | -20% | -8% | 13% of 2566 | +35748% |
| soltracker | 3487 | 3467 | -16% | -48% | 3405 | -29% | -59% | 3102 | -40% | -64% | 15% of 3470 | +111% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7123 | 7097 | -13% | -15% | 7021 | -25% | -43% | 6594 | -31% | -52% | 18% of 7104 | +13052% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1911 | 1905 | -6% | -3% | 1889 | -32% | -28% | 1802 | -33% | -46% | 21% of 1906 | +48294% |
| pass | 5212 | 5192 | -16% | -22% | 5132 | -22% | -46% | 4792 | -31% | -53% | 17% of 5198 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4435 | 4413 | -17% | -46% | 4346 | -30% | -58% | 4004 | -39% | -64% | 17% of 4417 | +101% |
| yes | 2688 | 2684 | -7% | -0% | 2675 | -16% | -3% | 2590 | -20% | -7% | 19% of 2687 | +34104% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4541 | 4517 | -14% | -38% | 4455 | -28% | -55% | 4160 | -38% | -61% | 20% of 4524 | +98% |
| yes | 2568 | 2566 | -12% | -1% | 2552 | -18% | -4% | 2420 | -20% | -8% | 13% of 2566 | +35748% |
