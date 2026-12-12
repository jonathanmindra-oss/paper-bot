# Coin tracker

Updated 2026-12-12 03:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 9283 (each once, at first sight)
- Scam filter: 6846 pass, 2437 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3097 | 3091 | -14% | -2% | 3054 | -22% | -8% | 2961 | -26% | -14% | 16% of 3091 | +29885% |
| soltracker | 5152 | 5134 | -17% | -49% | 5040 | -30% | -60% | 4728 | -34% | -64% | 15% of 5137 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 9283 | 9256 | -15% | -26% | 9126 | -27% | -51% | 8726 | -31% | -57% | 18% of 9263 | +10065% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2437 | 2435 | -7% | -6% | 2401 | -34% | -50% | 2294 | -35% | -58% | 23% of 2436 | +38025% |
| pass | 6846 | 6821 | -18% | -33% | 6725 | -24% | -51% | 6432 | -30% | -57% | 16% of 6827 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6242 | 6220 | -18% | -49% | 6120 | -31% | -60% | 5782 | -35% | -65% | 17% of 6224 | +101% |
| yes | 3041 | 3036 | -8% | -1% | 3006 | -18% | -4% | 2944 | -23% | -9% | 20% of 3039 | +30357% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6160 | 6139 | -15% | -43% | 6046 | -29% | -57% | 5739 | -33% | -62% | 19% of 6146 | +99% |
| yes | 3097 | 3091 | -14% | -2% | 3054 | -22% | -8% | 2961 | -26% | -14% | 16% of 3091 | +29885% |
