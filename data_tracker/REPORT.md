# Coin tracker

Updated 2026-12-13 03:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 9885 (each once, at first sight)
- Scam filter: 7242 pass, 2643 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3234 | 3228 | -15% | -2% | 3192 | -23% | -9% | 3097 | -27% | -15% | 17% of 3228 | +28596% |
| soltracker | 5623 | 5595 | -17% | -50% | 5480 | -31% | -60% | 5150 | -35% | -64% | 15% of 5598 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 9885 | 9847 | -15% | -29% | 9697 | -28% | -53% | 9277 | -32% | -58% | 18% of 9854 | +9478% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2643 | 2629 | -8% | -8% | 2577 | -35% | -53% | 2436 | -36% | -60% | 23% of 2630 | +35439% |
| pass | 7242 | 7218 | -18% | -35% | 7120 | -25% | -52% | 6841 | -31% | -58% | 17% of 7224 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6751 | 6721 | -19% | -49% | 6597 | -32% | -60% | 6239 | -36% | -65% | 17% of 6725 | +102% |
| yes | 3134 | 3126 | -8% | -1% | 3100 | -19% | -4% | 3038 | -23% | -10% | 21% of 3129 | +29439% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6625 | 6593 | -16% | -44% | 6479 | -30% | -58% | 6154 | -35% | -62% | 19% of 6600 | +101% |
| yes | 3234 | 3228 | -15% | -2% | 3192 | -23% | -9% | 3097 | -27% | -15% | 17% of 3228 | +28596% |
