# Coin tracker

Updated 2026-12-15 20:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 11465 (each once, at first sight)
- Scam filter: 8239 pass, 3226 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3518 | 3506 | -15% | -2% | 3480 | -25% | -11% | 3400 | -29% | -19% | 18% of 3506 | +26236% |
| soltracker | 6930 | 6902 | -18% | -51% | 6786 | -32% | -61% | 6444 | -37% | -65% | 16% of 6906 | +105% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 11465 | 11423 | -16% | -34% | 11281 | -29% | -55% | 10861 | -34% | -60% | 18% of 11431 | +8160% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3226 | 3217 | -10% | -19% | 3153 | -38% | -58% | 3008 | -40% | -63% | 23% of 3218 | +28983% |
| pass | 8239 | 8206 | -18% | -37% | 8128 | -26% | -54% | 7853 | -31% | -59% | 16% of 8213 | +81% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 8116 | 8082 | -19% | -51% | 7959 | -33% | -61% | 7598 | -38% | -65% | 17% of 8087 | +100% |
| yes | 3349 | 3341 | -8% | -1% | 3322 | -20% | -5% | 3263 | -24% | -11% | 21% of 3344 | +27477% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7921 | 7891 | -16% | -47% | 7775 | -31% | -58% | 7435 | -36% | -63% | 18% of 7899 | +99% |
| yes | 3518 | 3506 | -15% | -2% | 3480 | -25% | -11% | 3400 | -29% | -19% | 18% of 3506 | +26236% |
