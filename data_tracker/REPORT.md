# Coin tracker

Updated 2026-12-05 22:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5585 (each once, at first sight)
- Scam filter: 4047 pass, 1538 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 948 | 936 | -7% | -7% | 892 | -32% | -29% | 813 | -41% | -51% | 34% of 940 | +65% |
| jup_trend | 2211 | 2206 | -10% | -1% | 2169 | -16% | -3% | 2013 | -20% | -6% | 11% of 2206 | +42046% |
| soltracker | 2565 | 2556 | -15% | -49% | 2469 | -24% | -59% | 2186 | -38% | -64% | 14% of 2559 | +120% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5585 | 5559 | -12% | -10% | 5397 | -21% | -36% | 4883 | -30% | -51% | 16% of 5566 | +16955% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1538 | 1532 | -6% | -2% | 1494 | -28% | -15% | 1361 | -30% | -33% | 17% of 1533 | +61024% |
| pass | 4047 | 4027 | -14% | -16% | 3903 | -18% | -41% | 3522 | -30% | -52% | 15% of 4033 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3241 | 3225 | -16% | -47% | 3106 | -27% | -59% | 2762 | -39% | -64% | 16% of 3229 | +109% |
| yes | 2344 | 2334 | -7% | -0% | 2291 | -13% | -3% | 2121 | -18% | -6% | 15% of 2337 | +39808% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3360 | 3339 | -13% | -40% | 3214 | -24% | -56% | 2856 | -37% | -62% | 19% of 3346 | +106% |
| yes | 2211 | 2206 | -10% | -1% | 2169 | -16% | -3% | 2013 | -20% | -6% | 11% of 2206 | +42046% |
