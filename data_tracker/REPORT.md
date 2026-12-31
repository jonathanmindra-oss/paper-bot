# Coin tracker

Updated 2026-12-31 17:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 21037 (each once, at first sight)
- Scam filter: 14351 pass, 6686 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5428 | 5422 | -18% | -12% | 5394 | -32% | -42% | 5292 | -35% | -59% | 23% of 5422 | +17659% |
| soltracker | 14708 | 14692 | -19% | -50% | 14612 | -33% | -59% | 14274 | -37% | -64% | 15% of 14699 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 21037 | 21011 | -18% | -44% | 20904 | -32% | -58% | 20471 | -36% | -63% | 18% of 21022 | +4629% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6686 | 6680 | -15% | -41% | 6641 | -40% | -60% | 6507 | -43% | -65% | 23% of 6684 | +13815% |
| pass | 14351 | 14331 | -20% | -44% | 14263 | -28% | -56% | 13964 | -33% | -62% | 16% of 14338 | +351% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16379 | 16361 | -20% | -51% | 16273 | -34% | -60% | 15918 | -38% | -65% | 17% of 16369 | +99% |
| yes | 4658 | 4650 | -11% | -2% | 4631 | -25% | -12% | 4553 | -27% | -22% | 25% of 4653 | +20552% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15583 | 15563 | -18% | -48% | 15484 | -32% | -58% | 15153 | -36% | -63% | 17% of 15574 | +99% |
| yes | 5428 | 5422 | -18% | -12% | 5394 | -32% | -42% | 5292 | -35% | -59% | 23% of 5422 | +17659% |
