# Coin tracker

Updated 2026-12-15 01:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 10993 (each once, at first sight)
- Scam filter: 7944 pass, 3049 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3428 | 3424 | -14% | -2% | 3389 | -24% | -10% | 3313 | -28% | -18% | 18% of 3424 | +26938% |
| soltracker | 6545 | 6521 | -19% | -51% | 6386 | -31% | -60% | 6056 | -37% | -65% | 16% of 6524 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 10993 | 10961 | -16% | -33% | 10792 | -28% | -54% | 10388 | -34% | -60% | 18% of 10968 | +8527% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3049 | 3039 | -10% | -16% | 2978 | -37% | -56% | 2820 | -39% | -63% | 23% of 3040 | +30680% |
| pass | 7944 | 7922 | -18% | -37% | 7814 | -25% | -53% | 7568 | -32% | -59% | 16% of 7928 | +82% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7705 | 7679 | -20% | -51% | 7537 | -32% | -61% | 7188 | -38% | -65% | 17% of 7683 | +101% |
| yes | 3288 | 3282 | -8% | -1% | 3255 | -19% | -5% | 3200 | -24% | -11% | 21% of 3285 | +28041% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7539 | 7511 | -17% | -46% | 7377 | -30% | -58% | 7049 | -36% | -63% | 19% of 7518 | +101% |
| yes | 3428 | 3424 | -14% | -2% | 3389 | -24% | -10% | 3313 | -28% | -18% | 18% of 3424 | +26938% |
