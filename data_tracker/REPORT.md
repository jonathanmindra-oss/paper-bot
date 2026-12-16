# Coin tracker

Updated 2026-12-16 01:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 11624 (each once, at first sight)
- Scam filter: 8343 pass, 3281 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3561 | 3555 | -15% | -2% | 3505 | -25% | -11% | 3430 | -29% | -19% | 18% of 3555 | +26049% |
| soltracker | 7050 | 7025 | -18% | -51% | 6904 | -30% | -61% | 6555 | -37% | -65% | 16% of 7030 | +110% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 11624 | 11589 | -16% | -34% | 11424 | -28% | -55% | 11001 | -34% | -60% | 18% of 11598 | +8062% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3281 | 3270 | -10% | -19% | 3217 | -38% | -58% | 3053 | -40% | -63% | 23% of 3272 | +28410% |
| pass | 8343 | 8319 | -19% | -38% | 8207 | -24% | -54% | 7948 | -31% | -59% | 16% of 8326 | +84% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 8243 | 8216 | -19% | -51% | 8084 | -31% | -61% | 7714 | -38% | -65% | 17% of 8222 | +103% |
| yes | 3381 | 3373 | -8% | -1% | 3340 | -20% | -5% | 3287 | -24% | -11% | 21% of 3376 | +27329% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8037 | 8008 | -16% | -47% | 7893 | -29% | -58% | 7545 | -36% | -63% | 18% of 8017 | +103% |
| yes | 3561 | 3555 | -15% | -2% | 3505 | -25% | -11% | 3430 | -29% | -19% | 18% of 3555 | +26049% |
