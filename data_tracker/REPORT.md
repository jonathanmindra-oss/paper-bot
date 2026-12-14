# Coin tracker

Updated 2026-12-14 15:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 10686 (each once, at first sight)
- Scam filter: 7747 pass, 2939 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3361 | 3359 | -14% | -2% | 3337 | -24% | -9% | 3276 | -28% | -18% | 17% of 3359 | +27357% |
| soltracker | 6304 | 6280 | -18% | -51% | 6201 | -30% | -60% | 5824 | -36% | -65% | 16% of 6283 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 10686 | 10656 | -16% | -32% | 10555 | -28% | -54% | 10122 | -33% | -59% | 18% of 10663 | +8716% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2939 | 2930 | -10% | -14% | 2896 | -37% | -56% | 2724 | -38% | -62% | 23% of 2931 | +31546% |
| pass | 7747 | 7726 | -18% | -36% | 7659 | -24% | -53% | 7398 | -31% | -59% | 16% of 7732 | +82% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7448 | 7423 | -19% | -50% | 7340 | -32% | -61% | 6953 | -37% | -65% | 17% of 7427 | +101% |
| yes | 3238 | 3233 | -8% | -1% | 3215 | -19% | -4% | 3169 | -24% | -10% | 21% of 3236 | +28389% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7299 | 7271 | -17% | -46% | 7192 | -30% | -58% | 6820 | -36% | -63% | 19% of 7278 | +101% |
| yes | 3361 | 3359 | -14% | -2% | 3337 | -24% | -9% | 3276 | -28% | -18% | 17% of 3359 | +27357% |
