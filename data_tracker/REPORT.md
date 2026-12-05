# Coin tracker

Updated 2026-12-05 11:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5271 (each once, at first sight)
- Scam filter: 3822 pass, 1449 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 876 | 865 | -6% | -7% | 842 | -32% | -30% | 721 | -41% | -52% | 34% of 869 | +67% |
| jup_trend | 2132 | 2127 | -10% | -1% | 2098 | -16% | -3% | 1930 | -18% | -6% | 11% of 2127 | +43467% |
| soltracker | 2395 | 2375 | -14% | -50% | 2321 | -24% | -59% | 1978 | -37% | -64% | 14% of 2378 | +121% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5271 | 5236 | -11% | -9% | 5130 | -21% | -35% | 4509 | -29% | -49% | 16% of 5243 | +17833% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1449 | 1443 | -5% | -2% | 1425 | -27% | -15% | 1276 | -30% | -27% | 17% of 1444 | +63976% |
| pass | 3822 | 3793 | -14% | -15% | 3705 | -19% | -41% | 3233 | -29% | -52% | 15% of 3799 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3017 | 2993 | -15% | -48% | 2927 | -27% | -59% | 2487 | -39% | -64% | 16% of 2997 | +109% |
| yes | 2254 | 2243 | -7% | -0% | 2203 | -13% | -3% | 2022 | -17% | -5% | 15% of 2246 | +41398% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3125 | 3095 | -12% | -40% | 3018 | -25% | -56% | 2565 | -37% | -62% | 19% of 3102 | +107% |
| yes | 2132 | 2127 | -10% | -1% | 2098 | -16% | -3% | 1930 | -18% | -6% | 11% of 2127 | +43467% |
