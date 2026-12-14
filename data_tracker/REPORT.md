# Coin tracker

Updated 2026-12-14 00:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 10375 (each once, at first sight)
- Scam filter: 7561 pass, 2814 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3313 | 3304 | -14% | -2% | 3290 | -24% | -9% | 3215 | -28% | -17% | 17% of 3304 | +27746% |
| soltracker | 6039 | 6008 | -18% | -51% | 5894 | -32% | -60% | 5564 | -35% | -64% | 16% of 6011 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 10375 | 10331 | -16% | -31% | 10204 | -29% | -54% | 9803 | -33% | -59% | 18% of 10338 | +9012% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2814 | 2798 | -9% | -12% | 2753 | -36% | -56% | 2616 | -37% | -61% | 23% of 2799 | +33181% |
| pass | 7561 | 7533 | -18% | -35% | 7451 | -26% | -53% | 7187 | -31% | -58% | 17% of 7539 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7172 | 7139 | -19% | -50% | 7025 | -33% | -61% | 6688 | -37% | -65% | 17% of 7143 | +101% |
| yes | 3203 | 3192 | -8% | -1% | 3179 | -19% | -4% | 3115 | -24% | -10% | 21% of 3195 | +28709% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7036 | 7001 | -16% | -46% | 6888 | -31% | -58% | 6562 | -35% | -62% | 19% of 7008 | +100% |
| yes | 3313 | 3304 | -14% | -2% | 3290 | -24% | -9% | 3215 | -28% | -17% | 17% of 3304 | +27746% |
