# Coin tracker

Updated 2026-12-14 19:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 10800 (each once, at first sight)
- Scam filter: 7820 pass, 2980 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3391 | 3385 | -14% | -2% | 3353 | -24% | -9% | 3294 | -29% | -18% | 17% of 3385 | +27227% |
| soltracker | 6388 | 6360 | -18% | -51% | 6262 | -30% | -60% | 5917 | -37% | -65% | 16% of 6363 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 10800 | 10762 | -16% | -32% | 10632 | -28% | -54% | 10231 | -33% | -59% | 18% of 10769 | +8653% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2980 | 2971 | -10% | -15% | 2923 | -36% | -56% | 2765 | -38% | -63% | 23% of 2972 | +31256% |
| pass | 7820 | 7791 | -18% | -36% | 7709 | -25% | -53% | 7466 | -32% | -59% | 16% of 7797 | +81% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7540 | 7511 | -19% | -50% | 7403 | -32% | -61% | 7048 | -38% | -65% | 17% of 7515 | +101% |
| yes | 3260 | 3251 | -8% | -1% | 3229 | -19% | -4% | 3183 | -24% | -10% | 21% of 3254 | +28266% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7383 | 7351 | -17% | -46% | 7253 | -30% | -58% | 6911 | -36% | -63% | 19% of 7358 | +100% |
| yes | 3391 | 3385 | -14% | -2% | 3353 | -24% | -9% | 3294 | -29% | -18% | 17% of 3385 | +27227% |
