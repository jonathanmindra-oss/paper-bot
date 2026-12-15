# Coin tracker

Updated 2026-12-15 23:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 11553 (each once, at first sight)
- Scam filter: 8295 pass, 3258 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3539 | 3531 | -15% | -2% | 3492 | -25% | -11% | 3420 | -29% | -19% | 18% of 3531 | +26146% |
| soltracker | 7000 | 6967 | -18% | -51% | 6825 | -32% | -61% | 6494 | -37% | -65% | 16% of 6971 | +105% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 11553 | 11510 | -16% | -34% | 11332 | -29% | -55% | 10930 | -34% | -60% | 18% of 11518 | +8124% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3258 | 3245 | -10% | -19% | 3177 | -38% | -58% | 3030 | -40% | -63% | 23% of 3246 | +28765% |
| pass | 8295 | 8265 | -18% | -37% | 8155 | -26% | -54% | 7900 | -31% | -59% | 16% of 8272 | +81% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 8190 | 8155 | -19% | -51% | 8002 | -33% | -61% | 7651 | -38% | -65% | 17% of 8160 | +99% |
| yes | 3363 | 3355 | -8% | -1% | 3330 | -20% | -5% | 3279 | -24% | -11% | 21% of 3358 | +27411% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7988 | 7953 | -16% | -47% | 7814 | -31% | -58% | 7484 | -36% | -63% | 18% of 7961 | +99% |
| yes | 3539 | 3531 | -15% | -2% | 3492 | -25% | -11% | 3420 | -29% | -19% | 18% of 3531 | +26146% |
