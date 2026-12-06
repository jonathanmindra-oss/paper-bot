# Coin tracker

Updated 2026-12-06 04:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5761 (each once, at first sight)
- Scam filter: 4167 pass, 1594 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1003 | 985 | -8% | -8% | 941 | -32% | -30% | 841 | -39% | -49% | 34% of 989 | +64% |
| jup_trend | 2244 | 2239 | -10% | -1% | 2211 | -16% | -3% | 2089 | -20% | -7% | 11% of 2239 | +41249% |
| soltracker | 2658 | 2646 | -15% | -49% | 2563 | -25% | -59% | 2302 | -38% | -64% | 14% of 2649 | +118% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5761 | 5727 | -12% | -10% | 5576 | -21% | -36% | 5101 | -30% | -51% | 16% of 5734 | +16413% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1594 | 1584 | -5% | -2% | 1536 | -28% | -17% | 1422 | -30% | -33% | 18% of 1585 | +59358% |
| pass | 4167 | 4143 | -15% | -17% | 4040 | -19% | -42% | 3679 | -30% | -52% | 16% of 4149 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3369 | 3348 | -16% | -47% | 3237 | -27% | -59% | 2902 | -39% | -64% | 17% of 3352 | +107% |
| yes | 2392 | 2379 | -7% | -0% | 2339 | -13% | -3% | 2199 | -18% | -6% | 16% of 2382 | +38993% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3503 | 3474 | -13% | -40% | 3351 | -25% | -56% | 2998 | -37% | -61% | 19% of 3481 | +104% |
| yes | 2244 | 2239 | -10% | -1% | 2211 | -16% | -3% | 2089 | -20% | -7% | 11% of 2239 | +41249% |
