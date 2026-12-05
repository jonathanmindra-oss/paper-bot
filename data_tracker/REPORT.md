# Coin tracker

Updated 2026-12-05 22:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5602 (each once, at first sight)
- Scam filter: 4060 pass, 1542 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 949 | 936 | -7% | -7% | 893 | -32% | -29% | 814 | -41% | -51% | 34% of 940 | +65% |
| jup_trend | 2215 | 2209 | -10% | -1% | 2175 | -15% | -3% | 2015 | -20% | -6% | 11% of 2209 | +41930% |
| soltracker | 2578 | 2556 | -15% | -49% | 2469 | -24% | -59% | 2199 | -38% | -64% | 14% of 2559 | +120% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5602 | 5562 | -12% | -10% | 5404 | -21% | -35% | 4899 | -30% | -51% | 16% of 5569 | +16933% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1542 | 1532 | -6% | -2% | 1499 | -27% | -15% | 1364 | -29% | -33% | 17% of 1533 | +60821% |
| pass | 4060 | 4030 | -14% | -16% | 3905 | -18% | -41% | 3535 | -30% | -52% | 15% of 4036 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3254 | 3228 | -16% | -47% | 3106 | -27% | -59% | 2776 | -39% | -64% | 16% of 3232 | +109% |
| yes | 2348 | 2334 | -7% | -0% | 2298 | -13% | -3% | 2123 | -18% | -6% | 15% of 2337 | +39687% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3373 | 3339 | -13% | -40% | 3215 | -24% | -56% | 2870 | -37% | -62% | 19% of 3346 | +106% |
| yes | 2215 | 2209 | -10% | -1% | 2175 | -15% | -3% | 2015 | -20% | -6% | 11% of 2209 | +41930% |
