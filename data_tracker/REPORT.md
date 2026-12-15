# Coin tracker

Updated 2026-12-15 00:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 10968 (each once, at first sight)
- Scam filter: 7928 pass, 3040 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3424 | 3418 | -14% | -2% | 3383 | -24% | -9% | 3310 | -28% | -18% | 18% of 3418 | +26986% |
| soltracker | 6524 | 6493 | -19% | -51% | 6361 | -31% | -60% | 6037 | -37% | -65% | 16% of 6496 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 10968 | 10927 | -16% | -32% | 10761 | -28% | -54% | 10366 | -34% | -60% | 18% of 10934 | +8551% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3040 | 3029 | -11% | -16% | 2971 | -37% | -56% | 2813 | -39% | -63% | 23% of 3030 | +30753% |
| pass | 7928 | 7898 | -18% | -36% | 7790 | -25% | -53% | 7553 | -32% | -59% | 16% of 7904 | +82% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7683 | 7650 | -20% | -50% | 7511 | -32% | -61% | 7168 | -38% | -65% | 17% of 7654 | +101% |
| yes | 3285 | 3277 | -8% | -1% | 3250 | -19% | -4% | 3198 | -24% | -11% | 21% of 3280 | +28084% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7518 | 7483 | -17% | -46% | 7352 | -30% | -58% | 7030 | -36% | -63% | 19% of 7490 | +101% |
| yes | 3424 | 3418 | -14% | -2% | 3383 | -24% | -9% | 3310 | -28% | -18% | 18% of 3418 | +26986% |
