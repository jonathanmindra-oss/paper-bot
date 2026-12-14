# Coin tracker

Updated 2026-12-14 16:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 10707 (each once, at first sight)
- Scam filter: 7758 pass, 2949 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3368 | 3359 | -14% | -2% | 3339 | -24% | -9% | 3283 | -28% | -18% | 17% of 3359 | +27341% |
| soltracker | 6318 | 6301 | -18% | -51% | 6224 | -31% | -60% | 5837 | -36% | -65% | 16% of 6304 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 10707 | 10677 | -16% | -32% | 10580 | -28% | -54% | 10140 | -33% | -59% | 18% of 10684 | +8695% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2949 | 2938 | -10% | -15% | 2905 | -37% | -56% | 2732 | -38% | -62% | 23% of 2939 | +31449% |
| pass | 7758 | 7739 | -18% | -36% | 7675 | -25% | -53% | 7408 | -31% | -59% | 16% of 7745 | +82% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7464 | 7444 | -19% | -50% | 7363 | -32% | -61% | 6968 | -37% | -65% | 17% of 7448 | +101% |
| yes | 3243 | 3233 | -8% | -1% | 3217 | -19% | -4% | 3172 | -24% | -10% | 21% of 3236 | +28372% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7313 | 7292 | -17% | -46% | 7215 | -30% | -58% | 6831 | -36% | -63% | 19% of 7299 | +100% |
| yes | 3368 | 3359 | -14% | -2% | 3339 | -24% | -9% | 3283 | -28% | -18% | 17% of 3359 | +27341% |
