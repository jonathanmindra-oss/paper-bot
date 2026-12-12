# Coin tracker

Updated 2026-12-12 07:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 9375 (each once, at first sight)
- Scam filter: 6914 pass, 2461 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3117 | 3108 | -14% | -2% | 3087 | -22% | -8% | 2982 | -26% | -14% | 16% of 3108 | +29566% |
| soltracker | 5224 | 5202 | -17% | -49% | 5113 | -30% | -60% | 4793 | -34% | -64% | 15% of 5205 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 9375 | 9340 | -15% | -26% | 9231 | -27% | -52% | 8810 | -31% | -58% | 18% of 9347 | +9951% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2461 | 2452 | -7% | -6% | 2429 | -34% | -50% | 2318 | -35% | -58% | 23% of 2453 | +37588% |
| pass | 6914 | 6888 | -18% | -33% | 6802 | -24% | -52% | 6492 | -30% | -57% | 16% of 6894 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6318 | 6292 | -18% | -49% | 6198 | -31% | -60% | 5855 | -35% | -65% | 17% of 6296 | +101% |
| yes | 3057 | 3048 | -8% | -1% | 3033 | -18% | -4% | 2955 | -23% | -9% | 20% of 3051 | +30088% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6232 | 6206 | -15% | -43% | 6118 | -29% | -57% | 5802 | -34% | -62% | 19% of 6213 | +99% |
| yes | 3117 | 3108 | -14% | -2% | 3087 | -22% | -8% | 2982 | -26% | -14% | 16% of 3108 | +29566% |
