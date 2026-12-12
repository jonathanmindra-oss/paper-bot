# Coin tracker

Updated 2026-12-12 01:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 9237 (each once, at first sight)
- Scam filter: 6807 pass, 2430 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3087 | 3080 | -14% | -2% | 3040 | -22% | -7% | 2943 | -26% | -13% | 16% of 3080 | +30022% |
| soltracker | 5115 | 5100 | -17% | -49% | 4997 | -29% | -60% | 4680 | -34% | -64% | 15% of 5103 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 9237 | 9211 | -15% | -26% | 9071 | -27% | -51% | 8663 | -31% | -57% | 18% of 9218 | +10125% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2430 | 2423 | -7% | -6% | 2389 | -34% | -49% | 2280 | -35% | -58% | 23% of 2424 | +38215% |
| pass | 6807 | 6788 | -17% | -32% | 6682 | -24% | -51% | 6383 | -29% | -57% | 16% of 6794 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6201 | 6182 | -18% | -49% | 6075 | -31% | -60% | 5730 | -35% | -65% | 17% of 6186 | +101% |
| yes | 3036 | 3029 | -8% | -1% | 2996 | -18% | -4% | 2933 | -23% | -9% | 20% of 3032 | +30458% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6124 | 6105 | -15% | -43% | 6005 | -29% | -57% | 5694 | -33% | -62% | 19% of 6112 | +100% |
| yes | 3087 | 3080 | -14% | -2% | 3040 | -22% | -7% | 2943 | -26% | -13% | 16% of 3080 | +30022% |
