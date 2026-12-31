# Coin tracker

Updated 2026-12-31 22:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 21155 (each once, at first sight)
- Scam filter: 14439 pass, 6716 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5465 | 5455 | -19% | -12% | 5423 | -32% | -43% | 5329 | -35% | -60% | 24% of 5455 | +17565% |
| soltracker | 14789 | 14772 | -19% | -50% | 14699 | -33% | -59% | 14392 | -37% | -64% | 15% of 14779 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 21155 | 21124 | -18% | -44% | 21019 | -32% | -58% | 20622 | -36% | -63% | 19% of 21135 | +4604% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6716 | 6706 | -15% | -41% | 6680 | -40% | -60% | 6554 | -43% | -65% | 23% of 6710 | +13734% |
| pass | 14439 | 14418 | -20% | -44% | 14339 | -28% | -56% | 14068 | -33% | -62% | 17% of 14425 | +350% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16469 | 16449 | -20% | -51% | 16368 | -34% | -60% | 16042 | -38% | -65% | 17% of 16457 | +99% |
| yes | 4686 | 4675 | -12% | -2% | 4651 | -24% | -12% | 4580 | -27% | -22% | 25% of 4678 | +20464% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15664 | 15643 | -18% | -48% | 15570 | -32% | -58% | 15267 | -36% | -63% | 17% of 15654 | +99% |
| yes | 5465 | 5455 | -19% | -12% | 5423 | -32% | -43% | 5329 | -35% | -60% | 24% of 5455 | +17565% |
