# Coin tracker

Updated 2026-12-05 13:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5309 (each once, at first sight)
- Scam filter: 3845 pass, 1464 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 877 | 873 | -6% | -7% | 847 | -32% | -30% | 727 | -41% | -52% | 34% of 877 | +66% |
| jup_trend | 2150 | 2132 | -10% | -1% | 2113 | -16% | -3% | 1932 | -18% | -6% | 11% of 2132 | +43160% |
| soltracker | 2414 | 2392 | -14% | -50% | 2337 | -24% | -59% | 1993 | -37% | -64% | 14% of 2395 | +122% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5309 | 5265 | -11% | -9% | 5166 | -21% | -35% | 4531 | -29% | -49% | 16% of 5272 | +17709% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1464 | 1448 | -5% | -2% | 1433 | -27% | -15% | 1281 | -30% | -27% | 17% of 1449 | +63619% |
| pass | 3845 | 3817 | -14% | -15% | 3733 | -18% | -41% | 3250 | -29% | -52% | 15% of 3823 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3038 | 3014 | -15% | -47% | 2943 | -27% | -59% | 2502 | -39% | -64% | 16% of 3018 | +110% |
| yes | 2271 | 2251 | -7% | -0% | 2223 | -13% | -3% | 2029 | -17% | -5% | 15% of 2254 | +41025% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3145 | 3119 | -12% | -40% | 3039 | -24% | -56% | 2585 | -37% | -62% | 19% of 3126 | +107% |
| yes | 2150 | 2132 | -10% | -1% | 2113 | -16% | -3% | 1932 | -18% | -6% | 11% of 2132 | +43160% |
