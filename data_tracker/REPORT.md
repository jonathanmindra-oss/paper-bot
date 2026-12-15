# Coin tracker

Updated 2026-12-15 20:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 11448 (each once, at first sight)
- Scam filter: 8227 pass, 3221 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3509 | 3503 | -15% | -2% | 3478 | -25% | -10% | 3396 | -29% | -19% | 18% of 3503 | +26251% |
| soltracker | 6921 | 6885 | -18% | -51% | 6772 | -32% | -61% | 6421 | -37% | -65% | 16% of 6889 | +105% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 11448 | 11403 | -16% | -34% | 11265 | -29% | -55% | 10834 | -34% | -60% | 18% of 11411 | +8172% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3221 | 3210 | -10% | -19% | 3147 | -38% | -58% | 2996 | -40% | -63% | 23% of 3211 | +29038% |
| pass | 8227 | 8193 | -18% | -37% | 8118 | -26% | -54% | 7838 | -31% | -59% | 16% of 8200 | +81% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 8103 | 8064 | -19% | -51% | 7944 | -33% | -61% | 7574 | -38% | -65% | 17% of 8069 | +100% |
| yes | 3345 | 3339 | -8% | -1% | 3321 | -20% | -5% | 3260 | -24% | -11% | 21% of 3342 | +27485% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7913 | 7874 | -16% | -47% | 7761 | -31% | -58% | 7412 | -36% | -63% | 18% of 7882 | +99% |
| yes | 3509 | 3503 | -15% | -2% | 3478 | -25% | -10% | 3396 | -29% | -19% | 18% of 3503 | +26251% |
