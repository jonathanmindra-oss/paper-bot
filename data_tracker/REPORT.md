# Coin tracker

Updated 2026-12-06 14:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5996 (each once, at first sight)
- Scam filter: 4331 pass, 1665 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1069 | 1057 | -9% | -9% | 1023 | -33% | -32% | 877 | -39% | -47% | 35% of 1061 | +66% |
| jup_trend | 2282 | 2275 | -10% | -1% | 2262 | -16% | -3% | 2157 | -20% | -6% | 11% of 2275 | +40320% |
| soltracker | 2796 | 2776 | -15% | -50% | 2725 | -26% | -60% | 2440 | -39% | -64% | 15% of 2779 | +117% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5996 | 5957 | -12% | -11% | 5861 | -23% | -38% | 5341 | -30% | -51% | 17% of 5964 | +15619% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1665 | 1654 | -5% | -2% | 1621 | -29% | -20% | 1477 | -30% | -33% | 19% of 1655 | +56256% |
| pass | 4331 | 4303 | -15% | -18% | 4240 | -20% | -43% | 3864 | -30% | -52% | 16% of 4309 | +77% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3560 | 3533 | -15% | -47% | 3452 | -28% | -59% | 3068 | -40% | -64% | 17% of 3537 | +106% |
| yes | 2436 | 2424 | -7% | -0% | 2409 | -14% | -3% | 2273 | -18% | -6% | 16% of 2427 | +37862% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3700 | 3668 | -13% | -40% | 3585 | -27% | -56% | 3170 | -38% | -61% | 20% of 3675 | +103% |
| yes | 2282 | 2275 | -10% | -1% | 2262 | -16% | -3% | 2157 | -20% | -6% | 11% of 2275 | +40320% |
