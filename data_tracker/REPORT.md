# Coin tracker

Updated 2026-12-05 09:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5213 (each once, at first sight)
- Scam filter: 3772 pass, 1441 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 860 | 850 | -6% | -7% | 841 | -32% | -30% | 703 | -42% | -54% | 35% of 854 | +67% |
| jup_trend | 2122 | 2116 | -10% | -1% | 2088 | -16% | -3% | 1919 | -18% | -6% | 11% of 2116 | +43675% |
| soltracker | 2362 | 2347 | -13% | -50% | 2296 | -24% | -59% | 1935 | -37% | -64% | 14% of 2350 | +122% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5213 | 5182 | -11% | -9% | 5094 | -21% | -35% | 4437 | -29% | -49% | 16% of 5189 | +17959% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1441 | 1437 | -5% | -2% | 1420 | -27% | -15% | 1257 | -30% | -27% | 17% of 1438 | +64201% |
| pass | 3772 | 3745 | -14% | -15% | 3674 | -18% | -40% | 3180 | -28% | -52% | 15% of 3751 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2975 | 2955 | -15% | -48% | 2895 | -27% | -59% | 2431 | -39% | -64% | 16% of 2959 | +110% |
| yes | 2238 | 2227 | -7% | -0% | 2199 | -13% | -3% | 2006 | -16% | -5% | 15% of 2230 | +41473% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3077 | 3052 | -12% | -40% | 2992 | -24% | -56% | 2504 | -37% | -62% | 19% of 3059 | +108% |
| yes | 2122 | 2116 | -10% | -1% | 2088 | -16% | -3% | 1919 | -18% | -6% | 11% of 2116 | +43675% |
