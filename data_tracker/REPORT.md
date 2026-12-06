# Coin tracker

Updated 2026-12-06 00:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5667 (each once, at first sight)
- Scam filter: 4109 pass, 1558 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 964 | 948 | -8% | -7% | 916 | -31% | -29% | 828 | -40% | -50% | 34% of 952 | +65% |
| jup_trend | 2228 | 2223 | -10% | -1% | 2185 | -15% | -3% | 2071 | -19% | -6% | 11% of 2223 | +41738% |
| soltracker | 2617 | 2596 | -15% | -49% | 2511 | -25% | -59% | 2247 | -37% | -64% | 14% of 2599 | +120% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5667 | 5626 | -12% | -10% | 5475 | -21% | -36% | 5016 | -30% | -50% | 16% of 5633 | +16714% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1558 | 1549 | -6% | -2% | 1515 | -28% | -16% | 1403 | -29% | -31% | 17% of 1550 | +60180% |
| pass | 4109 | 4077 | -15% | -16% | 3960 | -19% | -42% | 3613 | -30% | -52% | 16% of 4083 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3304 | 3273 | -16% | -47% | 3164 | -27% | -59% | 2836 | -39% | -64% | 17% of 3277 | +108% |
| yes | 2363 | 2353 | -7% | -0% | 2311 | -13% | -2% | 2180 | -17% | -6% | 15% of 2356 | +39465% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3425 | 3389 | -13% | -40% | 3276 | -25% | -56% | 2931 | -37% | -62% | 19% of 3396 | +105% |
| yes | 2228 | 2223 | -10% | -1% | 2185 | -15% | -3% | 2071 | -19% | -6% | 11% of 2223 | +41738% |
