# Coin tracker

Updated 2026-12-06 12:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5927 (each once, at first sight)
- Scam filter: 4285 pass, 1642 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1053 | 1040 | -8% | -9% | 1012 | -33% | -32% | 873 | -39% | -46% | 35% of 1044 | +66% |
| jup_trend | 2268 | 2267 | -10% | -1% | 2252 | -16% | -3% | 2132 | -20% | -6% | 11% of 2267 | +40499% |
| soltracker | 2756 | 2747 | -15% | -50% | 2690 | -26% | -59% | 2393 | -39% | -64% | 15% of 2750 | +118% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5927 | 5904 | -12% | -11% | 5807 | -22% | -38% | 5266 | -30% | -51% | 17% of 5911 | +15764% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1642 | 1637 | -5% | -2% | 1605 | -29% | -19% | 1448 | -30% | -32% | 19% of 1638 | +56815% |
| pass | 4285 | 4267 | -15% | -18% | 4202 | -20% | -42% | 3818 | -30% | -52% | 16% of 4273 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3504 | 3486 | -16% | -47% | 3412 | -28% | -59% | 3015 | -40% | -64% | 17% of 3490 | +106% |
| yes | 2423 | 2418 | -7% | -0% | 2395 | -14% | -3% | 2251 | -18% | -6% | 16% of 2421 | +38083% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3645 | 3623 | -13% | -40% | 3541 | -26% | -56% | 3120 | -38% | -61% | 20% of 3630 | +104% |
| yes | 2268 | 2267 | -10% | -1% | 2252 | -16% | -3% | 2132 | -20% | -6% | 11% of 2267 | +40499% |
