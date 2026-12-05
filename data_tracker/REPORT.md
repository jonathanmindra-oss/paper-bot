# Coin tracker

Updated 2026-12-05 11:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5246 (each once, at first sight)
- Scam filter: 3802 pass, 1444 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 869 | 864 | -6% | -7% | 841 | -32% | -30% | 716 | -42% | -52% | 34% of 868 | +67% |
| jup_trend | 2130 | 2124 | -10% | -1% | 2095 | -16% | -3% | 1924 | -18% | -6% | 11% of 2124 | +43530% |
| soltracker | 2378 | 2363 | -13% | -50% | 2318 | -24% | -59% | 1968 | -37% | -64% | 14% of 2366 | +121% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5246 | 5220 | -11% | -9% | 5123 | -21% | -35% | 4488 | -29% | -49% | 16% of 5227 | +17857% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1444 | 1441 | -5% | -2% | 1425 | -27% | -15% | 1271 | -30% | -27% | 17% of 1442 | +63976% |
| pass | 3802 | 3779 | -14% | -15% | 3698 | -18% | -41% | 3217 | -29% | -52% | 15% of 3785 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2997 | 2980 | -15% | -47% | 2921 | -27% | -59% | 2473 | -39% | -64% | 16% of 2984 | +109% |
| yes | 2249 | 2240 | -7% | -0% | 2202 | -13% | -3% | 2015 | -16% | -5% | 15% of 2243 | +41416% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3102 | 3082 | -12% | -40% | 3014 | -24% | -56% | 2550 | -37% | -62% | 19% of 3089 | +107% |
| yes | 2130 | 2124 | -10% | -1% | 2095 | -16% | -3% | 1924 | -18% | -6% | 11% of 2124 | +43530% |
