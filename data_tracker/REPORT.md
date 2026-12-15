# Coin tracker

Updated 2026-12-15 18:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 11392 (each once, at first sight)
- Scam filter: 8188 pass, 3204 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3501 | 3493 | -14% | -2% | 3471 | -25% | -10% | 3386 | -29% | -19% | 18% of 3493 | +26303% |
| soltracker | 6872 | 6838 | -19% | -51% | 6741 | -32% | -61% | 6376 | -36% | -65% | 16% of 6842 | +105% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 11392 | 11346 | -17% | -34% | 11227 | -29% | -54% | 10779 | -33% | -60% | 18% of 11354 | +8199% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3204 | 3184 | -11% | -18% | 3134 | -38% | -58% | 2976 | -39% | -63% | 23% of 3185 | +29158% |
| pass | 8188 | 8162 | -19% | -37% | 8093 | -26% | -54% | 7803 | -31% | -59% | 16% of 8169 | +81% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 8051 | 8015 | -20% | -51% | 7909 | -33% | -61% | 7527 | -37% | -65% | 17% of 8020 | +100% |
| yes | 3341 | 3331 | -8% | -1% | 3318 | -20% | -5% | 3252 | -24% | -11% | 21% of 3334 | +27510% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7865 | 7827 | -17% | -47% | 7730 | -31% | -58% | 7367 | -36% | -63% | 18% of 7835 | +99% |
| yes | 3501 | 3493 | -14% | -2% | 3471 | -25% | -10% | 3386 | -29% | -19% | 18% of 3493 | +26303% |
