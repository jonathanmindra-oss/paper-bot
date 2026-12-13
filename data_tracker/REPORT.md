# Coin tracker

Updated 2026-12-13 08:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 9988 (each once, at first sight)
- Scam filter: 7309 pass, 2679 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3252 | 3248 | -15% | -2% | 3232 | -24% | -9% | 3126 | -27% | -16% | 17% of 3248 | +28243% |
| soltracker | 5709 | 5693 | -18% | -50% | 5612 | -31% | -60% | 5242 | -35% | -65% | 15% of 5696 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 9988 | 9964 | -16% | -30% | 9868 | -28% | -53% | 9397 | -32% | -58% | 18% of 9971 | +9316% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2679 | 2671 | -9% | -9% | 2638 | -36% | -54% | 2468 | -36% | -60% | 23% of 2672 | +34622% |
| pass | 7309 | 7293 | -18% | -35% | 7230 | -25% | -53% | 6929 | -31% | -58% | 17% of 7299 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6839 | 6822 | -19% | -50% | 6738 | -32% | -61% | 6338 | -36% | -65% | 17% of 6826 | +101% |
| yes | 3149 | 3142 | -8% | -1% | 3130 | -19% | -4% | 3059 | -23% | -10% | 21% of 3145 | +29158% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6710 | 6690 | -16% | -45% | 6610 | -30% | -58% | 6245 | -35% | -62% | 19% of 6697 | +100% |
| yes | 3252 | 3248 | -15% | -2% | 3232 | -24% | -9% | 3126 | -27% | -16% | 17% of 3248 | +28243% |
