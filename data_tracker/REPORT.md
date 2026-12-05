# Coin tracker

Updated 2026-12-05 15:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5389 (each once, at first sight)
- Scam filter: 3900 pass, 1489 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 893 | 879 | -6% | -7% | 860 | -31% | -29% | 769 | -41% | -52% | 34% of 883 | +66% |
| jup_trend | 2165 | 2158 | -10% | -1% | 2123 | -15% | -3% | 1950 | -19% | -6% | 11% of 2158 | +42956% |
| soltracker | 2464 | 2439 | -14% | -50% | 2364 | -24% | -59% | 2034 | -37% | -64% | 14% of 2442 | +122% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5389 | 5343 | -12% | -9% | 5216 | -21% | -35% | 4627 | -29% | -50% | 16% of 5350 | +17541% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1489 | 1478 | -5% | -2% | 1440 | -27% | -15% | 1311 | -29% | -30% | 17% of 1479 | +63310% |
| pass | 3900 | 3865 | -14% | -15% | 3776 | -18% | -41% | 3316 | -29% | -52% | 15% of 3871 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3099 | 3068 | -15% | -48% | 2979 | -26% | -59% | 2574 | -39% | -64% | 16% of 3072 | +110% |
| yes | 2290 | 2275 | -7% | -0% | 2237 | -13% | -3% | 2053 | -17% | -6% | 15% of 2278 | +40769% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3210 | 3171 | -12% | -40% | 3079 | -24% | -56% | 2663 | -37% | -62% | 19% of 3178 | +107% |
| yes | 2165 | 2158 | -10% | -1% | 2123 | -15% | -3% | 1950 | -19% | -6% | 11% of 2158 | +42956% |
