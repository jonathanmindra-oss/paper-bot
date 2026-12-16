# Coin tracker

Updated 2026-12-16 14:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 11896 (each once, at first sight)
- Scam filter: 8518 pass, 3378 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3607 | 3601 | -15% | -3% | 3586 | -25% | -12% | 3478 | -29% | -20% | 18% of 3601 | +25462% |
| soltracker | 7277 | 7241 | -18% | -51% | 7161 | -29% | -61% | 6772 | -37% | -65% | 16% of 7247 | +110% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 11896 | 11850 | -16% | -35% | 11756 | -27% | -55% | 11265 | -34% | -60% | 18% of 11860 | +7838% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3378 | 3364 | -10% | -21% | 3324 | -38% | -58% | 3147 | -40% | -64% | 23% of 3367 | +27500% |
| pass | 8518 | 8486 | -19% | -38% | 8432 | -23% | -54% | 8118 | -32% | -59% | 16% of 8493 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 8482 | 8444 | -19% | -51% | 8360 | -30% | -61% | 7944 | -38% | -65% | 17% of 8451 | +104% |
| yes | 3414 | 3406 | -9% | -1% | 3396 | -20% | -5% | 3321 | -25% | -11% | 21% of 3409 | +26880% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8263 | 8223 | -17% | -47% | 8144 | -28% | -58% | 7761 | -36% | -63% | 19% of 8233 | +104% |
| yes | 3607 | 3601 | -15% | -3% | 3586 | -25% | -12% | 3478 | -29% | -20% | 18% of 3601 | +25462% |
