# Coin tracker

Updated 2026-12-05 09:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5196 (each once, at first sight)
- Scam filter: 3758 pass, 1438 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 854 | 850 | -6% | -7% | 839 | -32% | -31% | 701 | -42% | -54% | 35% of 854 | +67% |
| jup_trend | 2117 | 2115 | -10% | -1% | 2085 | -16% | -3% | 1917 | -18% | -6% | 11% of 2115 | +43738% |
| soltracker | 2356 | 2341 | -13% | -50% | 2288 | -24% | -59% | 1925 | -37% | -64% | 14% of 2344 | +122% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5196 | 5175 | -11% | -9% | 5081 | -21% | -35% | 4423 | -29% | -49% | 16% of 5182 | +18004% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1438 | 1435 | -5% | -2% | 1416 | -27% | -15% | 1253 | -30% | -27% | 17% of 1436 | +64381% |
| pass | 3758 | 3740 | -14% | -15% | 3665 | -18% | -40% | 3170 | -28% | -51% | 15% of 3746 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2965 | 2949 | -15% | -48% | 2886 | -27% | -59% | 2419 | -39% | -64% | 16% of 2953 | +110% |
| yes | 2231 | 2226 | -7% | -0% | 2195 | -13% | -3% | 2004 | -16% | -5% | 15% of 2229 | +41548% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3065 | 3046 | -12% | -40% | 2982 | -24% | -56% | 2492 | -37% | -62% | 19% of 3053 | +108% |
| yes | 2117 | 2115 | -10% | -1% | 2085 | -16% | -3% | 1917 | -18% | -6% | 11% of 2115 | +43738% |
