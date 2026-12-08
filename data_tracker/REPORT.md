# Coin tracker

Updated 2026-12-08 02:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6947 (each once, at first sight)
- Scam filter: 5074 pass, 1873 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1133 | -40% | -50% | 36% of 1242 | +63% |
| jup_trend | 2530 | 2523 | -11% | -1% | 2479 | -17% | -4% | 2374 | -20% | -8% | 13% of 2523 | +36799% |
| soltracker | 3348 | 3332 | -15% | -48% | 3229 | -28% | -59% | 2994 | -40% | -64% | 15% of 3335 | +114% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6947 | 6921 | -13% | -14% | 6778 | -24% | -42% | 6338 | -32% | -52% | 18% of 6928 | +13518% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1873 | 1869 | -5% | -2% | 1841 | -31% | -27% | 1755 | -33% | -43% | 20% of 1870 | +49551% |
| pass | 5074 | 5052 | -15% | -21% | 4937 | -21% | -45% | 4583 | -31% | -54% | 17% of 5058 | +77% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4282 | 4261 | -16% | -46% | 4144 | -29% | -58% | 3818 | -40% | -64% | 17% of 4265 | +103% |
| yes | 2665 | 2660 | -7% | -0% | 2634 | -16% | -3% | 2520 | -20% | -7% | 19% of 2663 | +34634% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4403 | 4384 | -14% | -38% | 4285 | -28% | -55% | 3950 | -39% | -61% | 20% of 4391 | +100% |
| yes | 2530 | 2523 | -11% | -1% | 2479 | -17% | -4% | 2374 | -20% | -8% | 13% of 2523 | +36799% |
