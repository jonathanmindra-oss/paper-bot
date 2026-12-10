# Coin tracker

Updated 2026-12-10 22:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 8601 (each once, at first sight)
- Scam filter: 6329 pass, 2272 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2916 | 2904 | -14% | -1% | 2857 | -20% | -6% | 2769 | -25% | -11% | 15% of 2904 | +31941% |
| soltracker | 4640 | 4616 | -17% | -49% | 4469 | -29% | -59% | 4117 | -32% | -64% | 15% of 4619 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 8601 | 8563 | -15% | -23% | 8373 | -26% | -49% | 7939 | -29% | -55% | 18% of 8570 | +10960% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2272 | 2263 | -7% | -5% | 2219 | -33% | -41% | 2118 | -33% | -55% | 22% of 2264 | +41132% |
| pass | 6329 | 6300 | -18% | -30% | 6154 | -23% | -50% | 5821 | -28% | -56% | 16% of 6306 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5682 | 5653 | -18% | -48% | 5495 | -30% | -60% | 5112 | -33% | -64% | 17% of 5657 | +100% |
| yes | 2919 | 2910 | -8% | -1% | 2878 | -18% | -4% | 2827 | -22% | -8% | 19% of 2913 | +31704% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 5659 | 5633 | -15% | -42% | 5490 | -29% | -56% | 5144 | -32% | -61% | 19% of 5640 | +98% |
| yes | 2916 | 2904 | -14% | -1% | 2857 | -20% | -6% | 2769 | -25% | -11% | 15% of 2904 | +31941% |
