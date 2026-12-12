# Coin tracker

Updated 2026-12-12 05:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 9338 (each once, at first sight)
- Scam filter: 6887 pass, 2451 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3106 | 3104 | -14% | -2% | 3076 | -22% | -8% | 2977 | -27% | -14% | 16% of 3104 | +29672% |
| soltracker | 5198 | 5176 | -17% | -49% | 5087 | -30% | -60% | 4779 | -34% | -64% | 15% of 5179 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 9338 | 9310 | -15% | -26% | 9194 | -27% | -51% | 8791 | -31% | -58% | 18% of 9317 | +9991% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2451 | 2446 | -7% | -6% | 2416 | -34% | -50% | 2311 | -35% | -58% | 23% of 2447 | +37790% |
| pass | 6887 | 6864 | -18% | -33% | 6778 | -24% | -52% | 6480 | -30% | -57% | 16% of 6870 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6288 | 6265 | -18% | -49% | 6169 | -31% | -60% | 5840 | -35% | -65% | 17% of 6269 | +101% |
| yes | 3050 | 3045 | -8% | -1% | 3025 | -18% | -4% | 2951 | -23% | -9% | 20% of 3048 | +30167% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6206 | 6180 | -15% | -43% | 6092 | -29% | -57% | 5788 | -34% | -62% | 19% of 6187 | +100% |
| yes | 3106 | 3104 | -14% | -2% | 3076 | -22% | -8% | 2977 | -27% | -14% | 16% of 3104 | +29672% |
