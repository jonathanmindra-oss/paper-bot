# Coin tracker

Updated 2026-12-13 18:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 10226 (each once, at first sight)
- Scam filter: 7464 pass, 2762 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3292 | 3290 | -15% | -2% | 3270 | -24% | -9% | 3176 | -28% | -17% | 17% of 3290 | +27916% |
| soltracker | 5910 | 5879 | -17% | -51% | 5773 | -32% | -60% | 5423 | -35% | -65% | 16% of 5882 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 10226 | 10189 | -15% | -30% | 10066 | -28% | -53% | 9625 | -32% | -59% | 18% of 10196 | +9134% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2762 | 2745 | -8% | -10% | 2704 | -36% | -55% | 2546 | -37% | -61% | 23% of 2746 | +33780% |
| pass | 7464 | 7444 | -18% | -35% | 7362 | -25% | -53% | 7079 | -31% | -58% | 17% of 7450 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7042 | 7010 | -19% | -50% | 6902 | -33% | -61% | 6534 | -36% | -65% | 17% of 7014 | +101% |
| yes | 3184 | 3179 | -8% | -1% | 3164 | -19% | -4% | 3091 | -24% | -10% | 21% of 3182 | +28845% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6908 | 6873 | -16% | -45% | 6770 | -31% | -58% | 6423 | -35% | -62% | 19% of 6880 | +100% |
| yes | 3292 | 3290 | -15% | -2% | 3270 | -24% | -9% | 3176 | -28% | -17% | 17% of 3290 | +27916% |
