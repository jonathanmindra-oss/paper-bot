# Coin tracker

Updated 2026-12-15 22:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 11520 (each once, at first sight)
- Scam filter: 8274 pass, 3246 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3533 | 3525 | -15% | -2% | 3489 | -25% | -11% | 3412 | -29% | -19% | 18% of 3525 | +26168% |
| soltracker | 6971 | 6939 | -18% | -51% | 6814 | -32% | -61% | 6485 | -37% | -65% | 16% of 6943 | +105% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 11520 | 11477 | -16% | -34% | 11318 | -29% | -55% | 10913 | -34% | -60% | 18% of 11485 | +8134% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3246 | 3233 | -10% | -19% | 3172 | -38% | -58% | 3025 | -40% | -63% | 23% of 3234 | +28810% |
| pass | 8274 | 8244 | -18% | -37% | 8146 | -26% | -54% | 7888 | -31% | -59% | 16% of 8251 | +81% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 8160 | 8126 | -19% | -51% | 7990 | -33% | -61% | 7641 | -38% | -65% | 17% of 8131 | +99% |
| yes | 3360 | 3351 | -8% | -1% | 3328 | -20% | -5% | 3272 | -24% | -11% | 21% of 3354 | +27428% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7961 | 7926 | -16% | -47% | 7803 | -31% | -58% | 7475 | -36% | -63% | 18% of 7934 | +99% |
| yes | 3533 | 3525 | -15% | -2% | 3489 | -25% | -11% | 3412 | -29% | -19% | 18% of 3525 | +26168% |
