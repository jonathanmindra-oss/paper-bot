# Coin tracker

Updated 2026-12-16 14:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 11899 (each once, at first sight)
- Scam filter: 8521 pass, 3378 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3610 | 3605 | -15% | -3% | 3586 | -25% | -12% | 3478 | -29% | -20% | 18% of 3605 | +25462% |
| soltracker | 7277 | 7241 | -18% | -51% | 7169 | -29% | -61% | 6786 | -37% | -65% | 16% of 7247 | +110% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 11899 | 11854 | -16% | -35% | 11764 | -27% | -55% | 11279 | -34% | -60% | 18% of 11864 | +7832% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3378 | 3365 | -10% | -21% | 3329 | -38% | -59% | 3152 | -40% | -64% | 23% of 3368 | +27459% |
| pass | 8521 | 8489 | -19% | -38% | 8435 | -23% | -54% | 8127 | -32% | -59% | 16% of 8496 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 8484 | 8444 | -19% | -51% | 8368 | -30% | -61% | 7958 | -38% | -65% | 17% of 8451 | +104% |
| yes | 3415 | 3410 | -9% | -1% | 3396 | -20% | -5% | 3321 | -25% | -11% | 21% of 3413 | +26880% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8263 | 8223 | -17% | -47% | 8152 | -28% | -58% | 7775 | -36% | -63% | 19% of 8233 | +104% |
| yes | 3610 | 3605 | -15% | -3% | 3586 | -25% | -12% | 3478 | -29% | -20% | 18% of 3605 | +25462% |
