# Coin tracker

Updated 2026-12-10 10:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 8235 (each once, at first sight)
- Scam filter: 6048 pass, 2187 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2826 | 2823 | -13% | -1% | 2803 | -20% | -6% | 2699 | -24% | -10% | 15% of 2823 | +32555% |
| soltracker | 4356 | 4338 | -17% | -49% | 4256 | -29% | -59% | 3894 | -40% | -64% | 15% of 4341 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 8235 | 8210 | -14% | -21% | 8109 | -25% | -48% | 7650 | -33% | -55% | 18% of 8217 | +11314% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2187 | 2184 | -6% | -4% | 2162 | -33% | -40% | 2048 | -33% | -53% | 22% of 2185 | +42214% |
| pass | 6048 | 6026 | -17% | -28% | 5947 | -23% | -50% | 5602 | -34% | -55% | 16% of 6032 | +77% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5373 | 5353 | -18% | -48% | 5266 | -30% | -59% | 4871 | -40% | -64% | 17% of 5357 | +100% |
| yes | 2862 | 2857 | -8% | -0% | 2843 | -18% | -3% | 2779 | -22% | -8% | 19% of 2860 | +32093% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 14 | +2% | -59% | 0% of 26 | +30% |
| no | 5383 | 5361 | -15% | -41% | 5280 | -28% | -56% | 4937 | -39% | -61% | 20% of 5368 | +98% |
| yes | 2826 | 2823 | -13% | -1% | 2803 | -20% | -6% | 2699 | -24% | -10% | 15% of 2823 | +32555% |
