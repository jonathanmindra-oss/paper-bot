# Coin tracker

Updated 2026-12-10 14:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 8325 (each once, at first sight)
- Scam filter: 6117 pass, 2208 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2838 | 2833 | -13% | -1% | 2817 | -20% | -6% | 2715 | -24% | -10% | 15% of 2833 | +32393% |
| soltracker | 4435 | 4410 | -17% | -49% | 4316 | -29% | -59% | 3956 | -31% | -64% | 15% of 4413 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 8325 | 8292 | -14% | -21% | 8182 | -25% | -49% | 7727 | -29% | -55% | 18% of 8299 | +11214% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2208 | 2203 | -6% | -4% | 2177 | -33% | -40% | 2066 | -33% | -54% | 22% of 2204 | +41924% |
| pass | 6117 | 6089 | -17% | -29% | 6005 | -23% | -50% | 5661 | -27% | -55% | 16% of 6095 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5457 | 5429 | -18% | -48% | 5330 | -30% | -59% | 4938 | -33% | -64% | 17% of 5433 | +101% |
| yes | 2868 | 2863 | -8% | -0% | 2852 | -17% | -3% | 2789 | -22% | -8% | 19% of 2866 | +31992% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 14 | +2% | -59% | 0% of 26 | +30% |
| no | 5461 | 5433 | -15% | -41% | 5339 | -28% | -56% | 4998 | -32% | -61% | 19% of 5440 | +98% |
| yes | 2838 | 2833 | -13% | -1% | 2817 | -20% | -6% | 2715 | -24% | -10% | 15% of 2833 | +32393% |
