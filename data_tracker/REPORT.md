# Coin tracker

Updated 2026-12-10 13:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 8299 (each once, at first sight)
- Scam filter: 6095 pass, 2204 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2833 | 2833 | -13% | -1% | 2812 | -20% | -6% | 2709 | -24% | -10% | 15% of 2833 | +32450% |
| soltracker | 4413 | 4382 | -17% | -49% | 4299 | -29% | -60% | 3947 | -31% | -64% | 15% of 4385 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 8299 | 8264 | -14% | -21% | 8160 | -25% | -49% | 7712 | -29% | -55% | 18% of 8271 | +11244% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2204 | 2196 | -6% | -4% | 2174 | -33% | -40% | 2063 | -33% | -53% | 22% of 2197 | +41982% |
| pass | 6095 | 6068 | -17% | -28% | 5986 | -23% | -50% | 5649 | -27% | -55% | 16% of 6074 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5433 | 5401 | -18% | -48% | 5312 | -30% | -60% | 4926 | -33% | -64% | 17% of 5405 | +101% |
| yes | 2866 | 2863 | -8% | -0% | 2848 | -18% | -3% | 2786 | -22% | -8% | 19% of 2866 | +32037% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 14 | +2% | -59% | 0% of 26 | +30% |
| no | 5440 | 5405 | -15% | -41% | 5322 | -28% | -56% | 4989 | -31% | -61% | 19% of 5412 | +98% |
| yes | 2833 | 2833 | -13% | -1% | 2812 | -20% | -6% | 2709 | -24% | -10% | 15% of 2833 | +32450% |
