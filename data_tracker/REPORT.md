# Coin tracker

Updated 2026-12-31 17:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 21050 (each once, at first sight)
- Scam filter: 14357 pass, 6693 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5429 | 5423 | -18% | -12% | 5394 | -32% | -42% | 5292 | -35% | -59% | 23% of 5423 | +17659% |
| soltracker | 14720 | 14697 | -19% | -51% | 14612 | -33% | -59% | 14274 | -37% | -64% | 15% of 14704 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 21050 | 21017 | -18% | -44% | 20904 | -32% | -58% | 20471 | -36% | -63% | 18% of 21028 | +4629% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6693 | 6680 | -15% | -41% | 6641 | -40% | -60% | 6507 | -43% | -65% | 23% of 6684 | +13815% |
| pass | 14357 | 14337 | -20% | -44% | 14263 | -28% | -56% | 13964 | -33% | -62% | 16% of 14344 | +351% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16392 | 16366 | -20% | -51% | 16273 | -34% | -60% | 15918 | -38% | -65% | 17% of 16374 | +99% |
| yes | 4658 | 4651 | -11% | -2% | 4631 | -25% | -12% | 4553 | -27% | -22% | 25% of 4654 | +20552% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15595 | 15568 | -18% | -48% | 15484 | -32% | -58% | 15153 | -36% | -63% | 17% of 15579 | +99% |
| yes | 5429 | 5423 | -18% | -12% | 5394 | -32% | -42% | 5292 | -35% | -59% | 23% of 5423 | +17659% |
