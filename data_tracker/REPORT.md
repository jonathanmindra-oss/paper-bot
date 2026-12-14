# Coin tracker

Updated 2026-12-14 10:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 10586 (each once, at first sight)
- Scam filter: 7680 pass, 2906 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3339 | 3337 | -14% | -2% | 3318 | -24% | -9% | 3263 | -28% | -18% | 17% of 3337 | +27513% |
| soltracker | 6226 | 6200 | -18% | -51% | 6118 | -32% | -61% | 5740 | -36% | -65% | 15% of 6203 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 10586 | 10554 | -16% | -31% | 10455 | -29% | -54% | 10026 | -33% | -59% | 18% of 10561 | +8798% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2906 | 2896 | -10% | -13% | 2850 | -37% | -56% | 2693 | -38% | -62% | 23% of 2897 | +32055% |
| pass | 7680 | 7658 | -18% | -35% | 7605 | -26% | -53% | 7333 | -31% | -59% | 16% of 7664 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7366 | 7339 | -19% | -50% | 7250 | -33% | -61% | 6869 | -37% | -65% | 17% of 7343 | +100% |
| yes | 3220 | 3215 | -8% | -1% | 3205 | -19% | -4% | 3157 | -24% | -10% | 21% of 3218 | +28477% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7221 | 7191 | -16% | -46% | 7111 | -31% | -58% | 6737 | -35% | -63% | 19% of 7198 | +100% |
| yes | 3339 | 3337 | -14% | -2% | 3318 | -24% | -9% | 3263 | -28% | -18% | 17% of 3337 | +27513% |
