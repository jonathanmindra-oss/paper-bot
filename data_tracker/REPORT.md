# Coin tracker

Updated 2026-12-06 04:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5758 (each once, at first sight)
- Scam filter: 4166 pass, 1592 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1000 | 985 | -8% | -8% | 937 | -32% | -29% | 841 | -39% | -49% | 34% of 989 | +65% |
| jup_trend | 2243 | 2239 | -10% | -1% | 2210 | -16% | -3% | 2089 | -20% | -7% | 11% of 2239 | +41267% |
| soltracker | 2658 | 2646 | -15% | -49% | 2563 | -25% | -59% | 2302 | -38% | -64% | 14% of 2649 | +118% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5758 | 5727 | -12% | -10% | 5571 | -21% | -36% | 5101 | -30% | -51% | 16% of 5734 | +16427% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1592 | 1584 | -5% | -2% | 1534 | -28% | -17% | 1422 | -30% | -33% | 17% of 1585 | +59435% |
| pass | 4166 | 4143 | -15% | -17% | 4037 | -19% | -42% | 3679 | -30% | -52% | 16% of 4149 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3369 | 3348 | -16% | -47% | 3236 | -27% | -59% | 2902 | -39% | -64% | 17% of 3352 | +107% |
| yes | 2389 | 2379 | -7% | -0% | 2335 | -13% | -3% | 2199 | -18% | -6% | 16% of 2382 | +39060% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3501 | 3474 | -13% | -40% | 3347 | -25% | -56% | 2998 | -37% | -61% | 19% of 3481 | +104% |
| yes | 2243 | 2239 | -10% | -1% | 2210 | -16% | -3% | 2089 | -20% | -7% | 11% of 2239 | +41267% |
