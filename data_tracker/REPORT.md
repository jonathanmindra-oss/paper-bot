# Coin tracker

Updated 2026-12-05 10:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5243 (each once, at first sight)
- Scam filter: 3799 pass, 1444 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 869 | 860 | -6% | -7% | 841 | -32% | -30% | 712 | -42% | -53% | 34% of 864 | +67% |
| jup_trend | 2127 | 2123 | -10% | -1% | 2091 | -16% | -3% | 1923 | -18% | -6% | 11% of 2123 | +43613% |
| soltracker | 2378 | 2363 | -13% | -50% | 2310 | -24% | -59% | 1958 | -37% | -64% | 14% of 2366 | +122% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5243 | 5215 | -11% | -9% | 5111 | -21% | -35% | 4473 | -29% | -49% | 16% of 5222 | +17899% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1444 | 1440 | -5% | -2% | 1423 | -27% | -15% | 1267 | -30% | -27% | 17% of 1441 | +64065% |
| pass | 3799 | 3775 | -14% | -15% | 3688 | -18% | -41% | 3206 | -28% | -52% | 15% of 3781 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2997 | 2978 | -15% | -47% | 2912 | -27% | -59% | 2461 | -39% | -64% | 16% of 2982 | +109% |
| yes | 2246 | 2237 | -7% | -0% | 2199 | -13% | -3% | 2012 | -16% | -5% | 15% of 2240 | +41473% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3102 | 3078 | -12% | -40% | 3006 | -24% | -56% | 2536 | -37% | -62% | 19% of 3085 | +107% |
| yes | 2127 | 2123 | -10% | -1% | 2091 | -16% | -3% | 1923 | -18% | -6% | 11% of 2123 | +43613% |
