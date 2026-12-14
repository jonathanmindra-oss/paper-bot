# Coin tracker

Updated 2026-12-14 16:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 10695 (each once, at first sight)
- Scam filter: 7752 pass, 2943 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3366 | 3359 | -14% | -2% | 3337 | -24% | -9% | 3282 | -28% | -18% | 17% of 3359 | +27357% |
| soltracker | 6308 | 6292 | -18% | -51% | 6213 | -31% | -60% | 5837 | -36% | -65% | 16% of 6295 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 10695 | 10668 | -16% | -32% | 10567 | -28% | -54% | 10139 | -33% | -59% | 18% of 10675 | +8706% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2943 | 2934 | -10% | -14% | 2901 | -37% | -56% | 2731 | -38% | -62% | 23% of 2935 | +31492% |
| pass | 7752 | 7734 | -18% | -36% | 7666 | -24% | -53% | 7408 | -31% | -59% | 16% of 7740 | +81% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7453 | 7435 | -19% | -50% | 7352 | -32% | -61% | 6968 | -37% | -65% | 17% of 7439 | +101% |
| yes | 3242 | 3233 | -8% | -1% | 3215 | -19% | -4% | 3171 | -24% | -10% | 21% of 3236 | +28389% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7303 | 7283 | -17% | -46% | 7204 | -30% | -58% | 6831 | -36% | -63% | 19% of 7290 | +100% |
| yes | 3366 | 3359 | -14% | -2% | 3337 | -24% | -9% | 3282 | -28% | -18% | 17% of 3359 | +27357% |
