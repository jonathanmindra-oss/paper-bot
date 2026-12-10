# Coin tracker

Updated 2026-12-10 15:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 8326 (each once, at first sight)
- Scam filter: 6118 pass, 2208 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2839 | 2834 | -13% | -1% | 2820 | -20% | -6% | 2715 | -24% | -10% | 15% of 2834 | +32359% |
| soltracker | 4435 | 4410 | -17% | -49% | 4316 | -29% | -59% | 3967 | -31% | -64% | 15% of 4413 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 8326 | 8293 | -15% | -21% | 8185 | -25% | -49% | 7738 | -29% | -55% | 18% of 8300 | +11210% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2208 | 2203 | -6% | -4% | 2177 | -33% | -40% | 2068 | -33% | -54% | 22% of 2204 | +41924% |
| pass | 6118 | 6090 | -17% | -29% | 6008 | -23% | -50% | 5670 | -27% | -55% | 16% of 6096 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5457 | 5429 | -18% | -48% | 5331 | -30% | -59% | 4949 | -33% | -64% | 17% of 5433 | +101% |
| yes | 2869 | 2864 | -8% | -0% | 2854 | -17% | -3% | 2789 | -22% | -8% | 19% of 2867 | +31970% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 14 | +2% | -59% | 0% of 26 | +30% |
| no | 5461 | 5433 | -15% | -41% | 5339 | -28% | -56% | 5009 | -32% | -61% | 19% of 5440 | +98% |
| yes | 2839 | 2834 | -13% | -1% | 2820 | -20% | -6% | 2715 | -24% | -10% | 15% of 2834 | +32359% |
