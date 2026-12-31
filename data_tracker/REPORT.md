# Coin tracker

Updated 2026-12-31 16:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 21021 (each once, at first sight)
- Scam filter: 14337 pass, 6684 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5421 | 5411 | -18% | -12% | 5390 | -32% | -42% | 5283 | -35% | -59% | 23% of 5411 | +17672% |
| soltracker | 14699 | 14671 | -19% | -50% | 14593 | -33% | -59% | 14241 | -37% | -64% | 15% of 14678 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 21021 | 20980 | -18% | -44% | 20881 | -32% | -58% | 20429 | -36% | -63% | 18% of 20991 | +4634% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6684 | 6671 | -15% | -41% | 6630 | -40% | -60% | 6490 | -43% | -65% | 23% of 6675 | +13837% |
| pass | 14337 | 14309 | -20% | -44% | 14251 | -28% | -56% | 13939 | -33% | -62% | 16% of 14316 | +351% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16369 | 16337 | -20% | -51% | 16254 | -34% | -60% | 15881 | -38% | -65% | 17% of 16345 | +99% |
| yes | 4652 | 4643 | -11% | -2% | 4627 | -25% | -12% | 4548 | -27% | -22% | 25% of 4646 | +20569% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15574 | 15543 | -18% | -48% | 15465 | -32% | -58% | 15120 | -36% | -63% | 17% of 15554 | +99% |
| yes | 5421 | 5411 | -18% | -12% | 5390 | -32% | -42% | 5283 | -35% | -59% | 23% of 5411 | +17672% |
