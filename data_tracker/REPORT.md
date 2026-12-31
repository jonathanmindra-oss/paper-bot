# Coin tracker

Updated 2026-12-31 18:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 21071 (each once, at first sight)
- Scam filter: 14374 pass, 6697 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5437 | 5431 | -18% | -12% | 5401 | -32% | -42% | 5303 | -35% | -59% | 23% of 5431 | +17636% |
| soltracker | 14733 | 14713 | -19% | -50% | 14634 | -33% | -59% | 14318 | -37% | -64% | 15% of 14720 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 21071 | 21041 | -18% | -44% | 20933 | -32% | -58% | 20526 | -36% | -63% | 18% of 21052 | +4623% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6697 | 6690 | -15% | -41% | 6650 | -40% | -60% | 6523 | -43% | -65% | 23% of 6694 | +13796% |
| pass | 14374 | 14351 | -20% | -44% | 14283 | -28% | -56% | 14003 | -33% | -62% | 16% of 14358 | +351% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16408 | 16384 | -20% | -51% | 16297 | -34% | -60% | 15963 | -38% | -65% | 17% of 16392 | +99% |
| yes | 4663 | 4657 | -11% | -2% | 4636 | -24% | -12% | 4563 | -27% | -22% | 25% of 4660 | +20530% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15608 | 15584 | -18% | -48% | 15506 | -32% | -58% | 15197 | -36% | -63% | 17% of 15595 | +99% |
| yes | 5437 | 5431 | -18% | -12% | 5401 | -32% | -42% | 5303 | -35% | -59% | 23% of 5431 | +17636% |
