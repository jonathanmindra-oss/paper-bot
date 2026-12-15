# Coin tracker

Updated 2026-12-15 21:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 11481 (each once, at first sight)
- Scam filter: 8248 pass, 3233 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3521 | 3508 | -15% | -2% | 3480 | -25% | -11% | 3401 | -29% | -19% | 18% of 3508 | +26236% |
| soltracker | 6943 | 6917 | -18% | -51% | 6798 | -32% | -61% | 6444 | -37% | -65% | 16% of 6921 | +105% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 11481 | 11439 | -16% | -34% | 11293 | -29% | -55% | 10862 | -34% | -60% | 18% of 11447 | +8152% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3233 | 3220 | -10% | -19% | 3161 | -38% | -58% | 3008 | -40% | -63% | 23% of 3221 | +28910% |
| pass | 8248 | 8219 | -18% | -37% | 8132 | -26% | -54% | 7854 | -31% | -59% | 16% of 8226 | +81% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 8129 | 8098 | -19% | -51% | 7971 | -33% | -61% | 7598 | -38% | -65% | 17% of 8103 | +99% |
| yes | 3352 | 3341 | -8% | -1% | 3322 | -20% | -5% | 3264 | -24% | -11% | 21% of 3344 | +27477% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7934 | 7905 | -16% | -47% | 7787 | -31% | -58% | 7435 | -36% | -63% | 18% of 7913 | +99% |
| yes | 3521 | 3508 | -15% | -2% | 3480 | -25% | -11% | 3401 | -29% | -19% | 18% of 3508 | +26236% |
