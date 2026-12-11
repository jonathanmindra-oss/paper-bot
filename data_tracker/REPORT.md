# Coin tracker

Updated 2026-12-11 12:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 8904 (each once, at first sight)
- Scam filter: 6558 pass, 2346 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3006 | 3004 | -14% | -2% | 2977 | -22% | -7% | 2830 | -24% | -12% | 16% of 3004 | +30655% |
| soltracker | 4860 | 4845 | -17% | -49% | 4779 | -29% | -60% | 4373 | -33% | -64% | 15% of 4848 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 8904 | 8883 | -15% | -25% | 8791 | -26% | -51% | 8252 | -30% | -56% | 18% of 8890 | +10444% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2346 | 2340 | -7% | -6% | 2311 | -34% | -47% | 2193 | -34% | -57% | 22% of 2341 | +39499% |
| pass | 6558 | 6543 | -18% | -31% | 6480 | -23% | -51% | 6059 | -28% | -56% | 16% of 6549 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5926 | 5909 | -18% | -48% | 5840 | -30% | -60% | 5392 | -34% | -64% | 17% of 5913 | +100% |
| yes | 2978 | 2974 | -8% | -1% | 2951 | -18% | -4% | 2860 | -22% | -9% | 20% of 2977 | +30921% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 5872 | 5853 | -15% | -42% | 5788 | -28% | -57% | 5396 | -33% | -62% | 19% of 5860 | +99% |
| yes | 3006 | 3004 | -14% | -2% | 2977 | -22% | -7% | 2830 | -24% | -12% | 16% of 3004 | +30655% |
