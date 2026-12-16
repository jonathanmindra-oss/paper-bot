# Coin tracker

Updated 2026-12-16 01:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 11621 (each once, at first sight)
- Scam filter: 8342 pass, 3279 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3558 | 3553 | -15% | -2% | 3503 | -25% | -11% | 3429 | -29% | -19% | 18% of 3553 | +26064% |
| soltracker | 7050 | 7025 | -18% | -51% | 6887 | -30% | -61% | 6543 | -37% | -65% | 16% of 7030 | +110% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 11621 | 11587 | -16% | -34% | 11405 | -28% | -55% | 10988 | -34% | -60% | 18% of 11596 | +8075% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3279 | 3270 | -10% | -19% | 3210 | -38% | -58% | 3048 | -40% | -63% | 23% of 3272 | +28472% |
| pass | 8342 | 8317 | -19% | -38% | 8195 | -24% | -54% | 7940 | -32% | -59% | 16% of 8324 | +84% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 8242 | 8215 | -19% | -51% | 8066 | -31% | -61% | 7702 | -38% | -65% | 17% of 8221 | +103% |
| yes | 3379 | 3372 | -8% | -1% | 3339 | -20% | -5% | 3286 | -24% | -11% | 21% of 3375 | +27338% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8037 | 8008 | -16% | -47% | 7876 | -29% | -58% | 7533 | -36% | -63% | 18% of 8017 | +103% |
| yes | 3558 | 3553 | -15% | -2% | 3503 | -25% | -11% | 3429 | -29% | -19% | 18% of 3553 | +26064% |
