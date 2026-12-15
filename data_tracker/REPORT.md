# Coin tracker

Updated 2026-12-15 23:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 11575 (each once, at first sight)
- Scam filter: 8307 pass, 3268 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3547 | 3534 | -15% | -2% | 3494 | -25% | -11% | 3422 | -29% | -19% | 18% of 3534 | +26131% |
| soltracker | 7015 | 6980 | -18% | -51% | 6840 | -32% | -61% | 6513 | -37% | -65% | 16% of 6984 | +105% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 11575 | 11525 | -16% | -34% | 11349 | -29% | -55% | 10951 | -34% | -60% | 18% of 11533 | +8112% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3268 | 3247 | -10% | -19% | 3184 | -38% | -58% | 3033 | -40% | -63% | 23% of 3248 | +28702% |
| pass | 8307 | 8278 | -18% | -38% | 8165 | -26% | -54% | 7918 | -31% | -59% | 16% of 8285 | +81% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 8205 | 8168 | -19% | -51% | 8018 | -33% | -61% | 7670 | -38% | -65% | 17% of 8173 | +99% |
| yes | 3370 | 3357 | -8% | -1% | 3331 | -20% | -5% | 3281 | -24% | -11% | 21% of 3360 | +27403% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8002 | 7965 | -16% | -47% | 7829 | -31% | -58% | 7503 | -36% | -63% | 18% of 7973 | +99% |
| yes | 3547 | 3534 | -15% | -2% | 3494 | -25% | -11% | 3422 | -29% | -19% | 18% of 3534 | +26131% |
