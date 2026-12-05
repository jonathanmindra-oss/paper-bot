# Coin tracker

Updated 2026-12-05 19:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5500 (each once, at first sight)
- Scam filter: 3982 pass, 1518 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 923 | 909 | -7% | -7% | 873 | -31% | -28% | 798 | -41% | -51% | 34% of 913 | +65% |
| jup_trend | 2189 | 2180 | -10% | -1% | 2150 | -15% | -3% | 1978 | -19% | -6% | 11% of 2180 | +42417% |
| soltracker | 2525 | 2498 | -14% | -50% | 2412 | -24% | -59% | 2120 | -37% | -64% | 14% of 2501 | +120% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5500 | 5451 | -12% | -9% | 5303 | -21% | -35% | 4768 | -29% | -50% | 16% of 5458 | +17254% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1518 | 1508 | -5% | -2% | 1463 | -27% | -15% | 1338 | -30% | -31% | 17% of 1509 | +62316% |
| pass | 3982 | 3943 | -14% | -16% | 3840 | -18% | -41% | 3430 | -29% | -52% | 15% of 3949 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3184 | 3146 | -15% | -47% | 3035 | -27% | -59% | 2683 | -39% | -64% | 16% of 3150 | +109% |
| yes | 2316 | 2305 | -7% | -0% | 2268 | -13% | -3% | 2085 | -17% | -6% | 15% of 2308 | +40212% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3297 | 3257 | -13% | -40% | 3139 | -25% | -56% | 2776 | -37% | -62% | 19% of 3264 | +106% |
| yes | 2189 | 2180 | -10% | -1% | 2150 | -15% | -3% | 1978 | -19% | -6% | 11% of 2180 | +42417% |
