# Coin tracker

Updated 2026-12-13 07:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 9970 (each once, at first sight)
- Scam filter: 7298 pass, 2672 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3247 | 3245 | -15% | -2% | 3224 | -24% | -9% | 3117 | -27% | -16% | 17% of 3245 | +28313% |
| soltracker | 5696 | 5676 | -17% | -50% | 5583 | -31% | -60% | 5222 | -35% | -64% | 16% of 5679 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 9970 | 9944 | -16% | -30% | 9831 | -28% | -53% | 9369 | -32% | -58% | 18% of 9951 | +9350% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2672 | 2664 | -8% | -9% | 2621 | -36% | -54% | 2460 | -36% | -60% | 23% of 2665 | +34845% |
| pass | 7298 | 7280 | -18% | -35% | 7210 | -25% | -53% | 6909 | -31% | -58% | 17% of 7286 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6825 | 6804 | -19% | -50% | 6708 | -32% | -60% | 6315 | -36% | -65% | 17% of 6808 | +101% |
| yes | 3145 | 3140 | -8% | -1% | 3123 | -19% | -4% | 3054 | -23% | -10% | 21% of 3143 | +29223% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6697 | 6673 | -16% | -45% | 6581 | -30% | -58% | 6226 | -35% | -62% | 19% of 6680 | +100% |
| yes | 3247 | 3245 | -15% | -2% | 3224 | -24% | -9% | 3117 | -27% | -16% | 17% of 3245 | +28313% |
