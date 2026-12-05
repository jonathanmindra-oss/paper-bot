# Coin tracker

Updated 2026-12-05 23:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5633 (each once, at first sight)
- Scam filter: 4083 pass, 1550 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 952 | 945 | -8% | -7% | 902 | -32% | -29% | 821 | -40% | -50% | 34% of 949 | +65% |
| jup_trend | 2223 | 2215 | -10% | -1% | 2179 | -15% | -3% | 2063 | -20% | -6% | 11% of 2215 | +41853% |
| soltracker | 2599 | 2575 | -15% | -49% | 2486 | -24% | -59% | 2221 | -38% | -64% | 14% of 2578 | +120% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5633 | 5595 | -12% | -10% | 5431 | -21% | -36% | 4976 | -30% | -50% | 16% of 5602 | +16849% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1550 | 1541 | -6% | -2% | 1503 | -27% | -15% | 1396 | -29% | -31% | 17% of 1542 | +60660% |
| pass | 4083 | 4054 | -14% | -16% | 3928 | -18% | -42% | 3580 | -30% | -52% | 15% of 4060 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3277 | 3250 | -16% | -47% | 3129 | -27% | -59% | 2803 | -39% | -64% | 16% of 3254 | +108% |
| yes | 2356 | 2345 | -7% | -0% | 2302 | -13% | -3% | 2173 | -18% | -6% | 15% of 2348 | +39619% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3396 | 3366 | -13% | -40% | 3238 | -25% | -56% | 2899 | -37% | -62% | 19% of 3373 | +106% |
| yes | 2223 | 2215 | -10% | -1% | 2179 | -15% | -3% | 2063 | -20% | -6% | 11% of 2215 | +41853% |
