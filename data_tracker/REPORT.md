# Coin tracker

Updated 2026-12-14 18:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 10767 (each once, at first sight)
- Scam filter: 7795 pass, 2972 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3383 | 3376 | -14% | -2% | 3346 | -24% | -9% | 3290 | -28% | -18% | 17% of 3376 | +27283% |
| soltracker | 6363 | 6333 | -18% | -51% | 6250 | -30% | -60% | 5894 | -37% | -65% | 16% of 6336 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 10767 | 10726 | -16% | -32% | 10613 | -28% | -54% | 10204 | -33% | -59% | 18% of 10733 | +8669% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2972 | 2961 | -10% | -15% | 2915 | -36% | -56% | 2753 | -38% | -62% | 23% of 2962 | +31342% |
| pass | 7795 | 7765 | -18% | -36% | 7698 | -25% | -53% | 7451 | -32% | -59% | 16% of 7771 | +81% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7514 | 7479 | -20% | -50% | 7390 | -32% | -61% | 7025 | -38% | -65% | 17% of 7483 | +101% |
| yes | 3253 | 3247 | -8% | -1% | 3223 | -19% | -4% | 3179 | -24% | -10% | 21% of 3250 | +28319% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7358 | 7324 | -17% | -46% | 7241 | -30% | -58% | 6888 | -36% | -63% | 19% of 7331 | +101% |
| yes | 3383 | 3376 | -14% | -2% | 3346 | -24% | -9% | 3290 | -28% | -18% | 17% of 3376 | +27283% |
