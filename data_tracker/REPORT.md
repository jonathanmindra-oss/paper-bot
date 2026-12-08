# Coin tracker

Updated 2026-12-08 08:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7071 (each once, at first sight)
- Scam filter: 5169 pass, 1902 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1195 | -39% | -46% | 36% of 1242 | +63% |
| jup_trend | 2561 | 2554 | -12% | -1% | 2534 | -18% | -4% | 2404 | -20% | -8% | 14% of 2554 | +36001% |
| soltracker | 3442 | 3422 | -16% | -48% | 3349 | -29% | -59% | 3095 | -40% | -64% | 15% of 3425 | +112% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7071 | 7040 | -13% | -15% | 6948 | -24% | -42% | 6529 | -31% | -52% | 18% of 7047 | +13189% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1902 | 1898 | -6% | -3% | 1873 | -31% | -27% | 1787 | -32% | -45% | 20% of 1899 | +48706% |
| pass | 5169 | 5142 | -16% | -22% | 5075 | -22% | -46% | 4742 | -31% | -53% | 17% of 5148 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4386 | 4364 | -17% | -46% | 4284 | -30% | -58% | 3963 | -39% | -64% | 17% of 4368 | +101% |
| yes | 2685 | 2676 | -7% | -0% | 2664 | -16% | -3% | 2566 | -20% | -7% | 19% of 2679 | +34245% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4496 | 4472 | -14% | -38% | 4400 | -28% | -55% | 4111 | -38% | -61% | 20% of 4479 | +99% |
| yes | 2561 | 2554 | -12% | -1% | 2534 | -18% | -4% | 2404 | -20% | -8% | 14% of 2554 | +36001% |
