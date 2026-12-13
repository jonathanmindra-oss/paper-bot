# Coin tracker

Updated 2026-12-13 13:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 10082 (each once, at first sight)
- Scam filter: 7375 pass, 2707 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3270 | 3269 | -14% | -2% | 3247 | -24% | -9% | 3149 | -27% | -16% | 17% of 3269 | +28113% |
| soltracker | 5785 | 5762 | -18% | -50% | 5694 | -31% | -60% | 5310 | -35% | -65% | 15% of 5765 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 10082 | 10054 | -16% | -30% | 9964 | -28% | -53% | 9485 | -32% | -59% | 18% of 10061 | +9227% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2707 | 2702 | -8% | -9% | 2671 | -36% | -55% | 2497 | -36% | -60% | 23% of 2703 | +34195% |
| pass | 7375 | 7352 | -18% | -35% | 7293 | -25% | -53% | 6988 | -31% | -58% | 17% of 7358 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6915 | 6891 | -19% | -50% | 6822 | -32% | -61% | 6414 | -37% | -65% | 17% of 6895 | +101% |
| yes | 3167 | 3163 | -8% | -1% | 3142 | -19% | -4% | 3071 | -23% | -10% | 21% of 3166 | +29047% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6786 | 6759 | -16% | -45% | 6691 | -30% | -58% | 6310 | -35% | -62% | 19% of 6766 | +100% |
| yes | 3270 | 3269 | -14% | -2% | 3247 | -24% | -9% | 3149 | -27% | -16% | 17% of 3269 | +28113% |
