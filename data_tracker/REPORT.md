# Coin tracker

Updated 2026-12-13 20:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 10248 (each once, at first sight)
- Scam filter: 7477 pass, 2771 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3295 | 3292 | -15% | -2% | 3272 | -24% | -9% | 3184 | -28% | -17% | 17% of 3292 | +27899% |
| soltracker | 5930 | 5907 | -17% | -51% | 5790 | -32% | -60% | 5452 | -35% | -65% | 16% of 5910 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 10248 | 10219 | -15% | -30% | 10084 | -28% | -53% | 9661 | -32% | -59% | 18% of 10226 | +9118% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2771 | 2761 | -9% | -10% | 2710 | -36% | -55% | 2559 | -36% | -61% | 23% of 2762 | +33705% |
| pass | 7477 | 7458 | -18% | -35% | 7374 | -26% | -53% | 7102 | -31% | -58% | 17% of 7464 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7062 | 7038 | -19% | -50% | 6919 | -33% | -61% | 6567 | -36% | -65% | 17% of 7042 | +101% |
| yes | 3186 | 3181 | -8% | -1% | 3165 | -19% | -4% | 3094 | -23% | -10% | 21% of 3184 | +28836% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6927 | 6901 | -16% | -45% | 6786 | -31% | -58% | 6451 | -34% | -62% | 19% of 6908 | +100% |
| yes | 3295 | 3292 | -15% | -2% | 3272 | -24% | -9% | 3184 | -28% | -17% | 17% of 3292 | +27899% |
