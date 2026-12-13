# Coin tracker

Updated 2026-12-13 16:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 10161 (each once, at first sight)
- Scam filter: 7426 pass, 2735 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3283 | 3276 | -14% | -2% | 3263 | -24% | -9% | 3167 | -27% | -16% | 17% of 3276 | +27975% |
| soltracker | 5854 | 5823 | -17% | -51% | 5740 | -31% | -60% | 5369 | -36% | -65% | 15% of 5826 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 10161 | 10121 | -15% | -30% | 10026 | -28% | -53% | 9562 | -32% | -59% | 18% of 10128 | +9170% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2735 | 2724 | -8% | -10% | 2693 | -36% | -55% | 2529 | -37% | -60% | 23% of 2725 | +33917% |
| pass | 7426 | 7397 | -18% | -35% | 7333 | -25% | -53% | 7033 | -31% | -58% | 17% of 7403 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6986 | 6952 | -19% | -50% | 6869 | -32% | -61% | 6476 | -37% | -65% | 17% of 6956 | +101% |
| yes | 3175 | 3169 | -8% | -1% | 3157 | -19% | -4% | 3086 | -23% | -10% | 21% of 3172 | +28909% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6852 | 6819 | -16% | -45% | 6737 | -30% | -58% | 6369 | -35% | -62% | 19% of 6826 | +100% |
| yes | 3283 | 3276 | -14% | -2% | 3263 | -24% | -9% | 3167 | -27% | -16% | 17% of 3276 | +27975% |
