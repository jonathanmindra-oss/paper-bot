# Coin tracker

Updated 2026-12-13 15:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 10128 (each once, at first sight)
- Scam filter: 7403 pass, 2725 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3276 | 3273 | -15% | -2% | 3259 | -24% | -9% | 3158 | -27% | -16% | 17% of 3273 | +28010% |
| soltracker | 5826 | 5799 | -17% | -50% | 5722 | -31% | -60% | 5357 | -36% | -65% | 15% of 5802 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 10128 | 10094 | -15% | -30% | 10004 | -28% | -53% | 9541 | -32% | -59% | 18% of 10101 | +9190% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2725 | 2714 | -8% | -10% | 2684 | -36% | -55% | 2519 | -36% | -60% | 23% of 2715 | +34030% |
| pass | 7403 | 7380 | -18% | -35% | 7320 | -25% | -53% | 7022 | -31% | -58% | 17% of 7386 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6956 | 6928 | -19% | -50% | 6851 | -32% | -61% | 6463 | -37% | -65% | 17% of 6932 | +101% |
| yes | 3172 | 3166 | -8% | -1% | 3153 | -19% | -4% | 3078 | -23% | -10% | 21% of 3169 | +28946% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6826 | 6795 | -16% | -45% | 6719 | -30% | -58% | 6357 | -35% | -62% | 19% of 6802 | +100% |
| yes | 3276 | 3273 | -15% | -2% | 3259 | -24% | -9% | 3158 | -27% | -16% | 17% of 3273 | +28010% |
