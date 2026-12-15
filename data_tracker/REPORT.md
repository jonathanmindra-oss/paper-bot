# Coin tracker

Updated 2026-12-15 01:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 11009 (each once, at first sight)
- Scam filter: 7955 pass, 3054 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3432 | 3426 | -14% | -2% | 3393 | -24% | -10% | 3313 | -28% | -18% | 18% of 3426 | +26906% |
| soltracker | 6557 | 6532 | -19% | -51% | 6404 | -31% | -60% | 6085 | -37% | -65% | 16% of 6536 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 11009 | 10974 | -16% | -33% | 10814 | -28% | -54% | 10417 | -34% | -60% | 18% of 10982 | +8509% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3054 | 3046 | -11% | -16% | 2986 | -37% | -57% | 2832 | -39% | -63% | 23% of 3047 | +30598% |
| pass | 7955 | 7928 | -18% | -37% | 7828 | -25% | -53% | 7585 | -32% | -59% | 16% of 7935 | +82% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7718 | 7690 | -20% | -51% | 7556 | -32% | -61% | 7217 | -38% | -65% | 17% of 7695 | +101% |
| yes | 3291 | 3284 | -8% | -1% | 3258 | -19% | -5% | 3200 | -24% | -11% | 21% of 3287 | +28015% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7551 | 7522 | -17% | -46% | 7395 | -30% | -58% | 7078 | -36% | -63% | 19% of 7530 | +100% |
| yes | 3432 | 3426 | -14% | -2% | 3393 | -24% | -10% | 3313 | -28% | -18% | 18% of 3426 | +26906% |
