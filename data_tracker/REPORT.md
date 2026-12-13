# Coin tracker

Updated 2026-12-13 14:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 10090 (each once, at first sight)
- Scam filter: 7379 pass, 2711 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3272 | 3270 | -14% | -2% | 3249 | -24% | -9% | 3152 | -27% | -16% | 17% of 3270 | +28096% |
| soltracker | 5792 | 5772 | -17% | -50% | 5699 | -31% | -60% | 5319 | -35% | -65% | 15% of 5775 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 10090 | 10065 | -15% | -30% | 9971 | -28% | -53% | 9497 | -32% | -59% | 18% of 10072 | +9220% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2711 | 2704 | -8% | -9% | 2673 | -36% | -55% | 2500 | -36% | -60% | 23% of 2705 | +34170% |
| pass | 7379 | 7361 | -18% | -35% | 7298 | -25% | -53% | 6997 | -31% | -58% | 17% of 7367 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6922 | 6901 | -19% | -50% | 6828 | -33% | -61% | 6423 | -37% | -65% | 17% of 6905 | +101% |
| yes | 3168 | 3164 | -8% | -1% | 3143 | -19% | -4% | 3074 | -23% | -10% | 21% of 3167 | +29038% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6792 | 6769 | -16% | -45% | 6696 | -30% | -58% | 6319 | -35% | -62% | 19% of 6776 | +100% |
| yes | 3272 | 3270 | -14% | -2% | 3249 | -24% | -9% | 3152 | -27% | -16% | 17% of 3270 | +28096% |
