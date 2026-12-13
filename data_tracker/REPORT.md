# Coin tracker

Updated 2026-12-13 12:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 10049 (each once, at first sight)
- Scam filter: 7350 pass, 2699 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3267 | 3264 | -15% | -2% | 3245 | -24% | -9% | 3140 | -27% | -16% | 17% of 3264 | +28130% |
| soltracker | 5755 | 5739 | -17% | -50% | 5667 | -31% | -60% | 5284 | -35% | -65% | 15% of 5742 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 10049 | 10026 | -16% | -30% | 9935 | -28% | -53% | 9450 | -32% | -59% | 18% of 10033 | +9253% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2699 | 2693 | -8% | -9% | 2659 | -36% | -55% | 2487 | -36% | -60% | 23% of 2694 | +34349% |
| pass | 7350 | 7333 | -18% | -35% | 7276 | -25% | -53% | 6963 | -31% | -58% | 17% of 7339 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6885 | 6868 | -19% | -50% | 6795 | -32% | -61% | 6384 | -37% | -65% | 17% of 6872 | +101% |
| yes | 3164 | 3158 | -8% | -1% | 3140 | -19% | -4% | 3066 | -23% | -10% | 21% of 3161 | +29065% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6756 | 6736 | -16% | -45% | 6664 | -30% | -58% | 6284 | -35% | -62% | 19% of 6743 | +100% |
| yes | 3267 | 3264 | -15% | -2% | 3245 | -24% | -9% | 3140 | -27% | -16% | 17% of 3264 | +28130% |
