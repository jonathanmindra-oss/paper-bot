# Coin tracker

Updated 2026-12-05 15:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5380 (each once, at first sight)
- Scam filter: 3892 pass, 1488 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 892 | 877 | -6% | -7% | 856 | -32% | -29% | 768 | -41% | -52% | 34% of 881 | +66% |
| jup_trend | 2164 | 2157 | -10% | -1% | 2122 | -15% | -3% | 1949 | -19% | -6% | 11% of 2157 | +42977% |
| soltracker | 2457 | 2439 | -14% | -50% | 2360 | -24% | -59% | 2034 | -37% | -64% | 14% of 2442 | +122% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5380 | 5340 | -12% | -9% | 5207 | -21% | -35% | 4625 | -29% | -50% | 16% of 5347 | +17571% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1488 | 1477 | -5% | -2% | 1440 | -27% | -15% | 1310 | -29% | -30% | 17% of 1478 | +63310% |
| pass | 3892 | 3863 | -14% | -15% | 3767 | -18% | -41% | 3315 | -29% | -52% | 15% of 3869 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3092 | 3067 | -15% | -48% | 2972 | -26% | -59% | 2572 | -38% | -64% | 16% of 3071 | +110% |
| yes | 2288 | 2273 | -7% | -0% | 2235 | -13% | -3% | 2053 | -17% | -6% | 15% of 2276 | +40805% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3202 | 3169 | -12% | -40% | 3071 | -24% | -56% | 2662 | -37% | -62% | 19% of 3176 | +107% |
| yes | 2164 | 2157 | -10% | -1% | 2122 | -15% | -3% | 1949 | -19% | -6% | 11% of 2157 | +42977% |
