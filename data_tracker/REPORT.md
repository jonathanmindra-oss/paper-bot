# Coin tracker

Updated 2026-12-05 09:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5208 (each once, at first sight)
- Scam filter: 3768 pass, 1440 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 856 | 850 | -6% | -7% | 840 | -32% | -30% | 702 | -42% | -54% | 35% of 854 | +67% |
| jup_trend | 2121 | 2116 | -10% | -1% | 2086 | -16% | -3% | 1918 | -18% | -6% | 11% of 2116 | +43717% |
| soltracker | 2362 | 2347 | -13% | -50% | 2288 | -24% | -59% | 1925 | -37% | -64% | 14% of 2350 | +122% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5208 | 5182 | -11% | -9% | 5083 | -21% | -35% | 4425 | -29% | -49% | 16% of 5189 | +17997% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1440 | 1437 | -5% | -2% | 1416 | -27% | -15% | 1254 | -30% | -26% | 17% of 1438 | +64381% |
| pass | 3768 | 3745 | -14% | -15% | 3667 | -18% | -40% | 3171 | -28% | -51% | 15% of 3751 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2973 | 2955 | -15% | -48% | 2886 | -27% | -59% | 2420 | -39% | -64% | 16% of 2959 | +110% |
| yes | 2235 | 2227 | -7% | -0% | 2197 | -13% | -3% | 2005 | -16% | -5% | 15% of 2230 | +41511% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3073 | 3052 | -12% | -40% | 2983 | -24% | -56% | 2493 | -37% | -62% | 19% of 3059 | +108% |
| yes | 2121 | 2116 | -10% | -1% | 2086 | -16% | -3% | 1918 | -18% | -6% | 11% of 2116 | +43717% |
