# Coin tracker

Updated 2026-12-06 03:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5734 (each once, at first sight)
- Scam filter: 4149 pass, 1585 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 989 | 971 | -8% | -8% | 934 | -32% | -29% | 839 | -40% | -49% | 34% of 975 | +65% |
| jup_trend | 2239 | 2234 | -10% | -1% | 2203 | -16% | -3% | 2085 | -20% | -6% | 11% of 2234 | +41398% |
| soltracker | 2649 | 2629 | -15% | -49% | 2547 | -25% | -59% | 2288 | -38% | -64% | 14% of 2632 | +119% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5734 | 5692 | -12% | -10% | 5545 | -21% | -36% | 5081 | -30% | -51% | 16% of 5699 | +16504% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1585 | 1571 | -5% | -2% | 1528 | -28% | -17% | 1416 | -30% | -33% | 17% of 1572 | +59669% |
| pass | 4149 | 4121 | -15% | -17% | 4017 | -19% | -42% | 3665 | -30% | -52% | 16% of 4127 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3352 | 3322 | -16% | -47% | 3215 | -27% | -59% | 2886 | -39% | -64% | 17% of 3326 | +107% |
| yes | 2382 | 2370 | -7% | -0% | 2330 | -13% | -3% | 2195 | -18% | -6% | 15% of 2373 | +39143% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3481 | 3444 | -13% | -40% | 3328 | -25% | -56% | 2982 | -37% | -61% | 19% of 3451 | +105% |
| yes | 2239 | 2234 | -10% | -1% | 2203 | -16% | -3% | 2085 | -20% | -6% | 11% of 2234 | +41398% |
