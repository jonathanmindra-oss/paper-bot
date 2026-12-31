# Coin tracker

Updated 2026-12-31 16:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 21027 (each once, at first sight)
- Scam filter: 14343 pass, 6684 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5422 | 5413 | -18% | -12% | 5390 | -32% | -42% | 5285 | -35% | -59% | 23% of 5413 | +17672% |
| soltracker | 14704 | 14684 | -19% | -50% | 14593 | -33% | -59% | 14252 | -37% | -64% | 15% of 14691 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 21027 | 20995 | -18% | -44% | 20881 | -32% | -58% | 20442 | -36% | -63% | 18% of 21006 | +4634% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6684 | 6675 | -15% | -41% | 6630 | -40% | -60% | 6497 | -43% | -65% | 23% of 6679 | +13837% |
| pass | 14343 | 14320 | -20% | -44% | 14251 | -28% | -56% | 13945 | -33% | -62% | 16% of 14327 | +351% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16374 | 16351 | -20% | -51% | 16254 | -34% | -60% | 15893 | -38% | -65% | 17% of 16359 | +99% |
| yes | 4653 | 4644 | -11% | -2% | 4627 | -25% | -12% | 4549 | -27% | -22% | 25% of 4647 | +20569% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15579 | 15556 | -18% | -48% | 15465 | -32% | -58% | 15131 | -36% | -63% | 17% of 15567 | +99% |
| yes | 5422 | 5413 | -18% | -12% | 5390 | -32% | -42% | 5285 | -35% | -59% | 23% of 5413 | +17672% |
