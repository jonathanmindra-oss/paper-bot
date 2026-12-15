# Coin tracker

Updated 2026-12-15 00:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 10991 (each once, at first sight)
- Scam filter: 7942 pass, 3049 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3426 | 3423 | -14% | -2% | 3387 | -24% | -10% | 3313 | -28% | -18% | 17% of 3423 | +26954% |
| soltracker | 6545 | 6521 | -19% | -51% | 6376 | -31% | -60% | 6056 | -37% | -65% | 16% of 6524 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 10991 | 10960 | -16% | -33% | 10780 | -28% | -54% | 10388 | -34% | -60% | 18% of 10967 | +8536% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3049 | 3039 | -10% | -16% | 2976 | -37% | -57% | 2820 | -39% | -63% | 23% of 3040 | +30701% |
| pass | 7942 | 7921 | -18% | -37% | 7804 | -25% | -53% | 7568 | -32% | -59% | 16% of 7927 | +82% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7704 | 7679 | -20% | -51% | 7527 | -32% | -61% | 7188 | -38% | -65% | 17% of 7683 | +101% |
| yes | 3287 | 3281 | -8% | -1% | 3253 | -19% | -5% | 3200 | -24% | -11% | 21% of 3284 | +28058% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7539 | 7511 | -17% | -46% | 7367 | -30% | -58% | 7049 | -36% | -63% | 19% of 7518 | +101% |
| yes | 3426 | 3423 | -14% | -2% | 3387 | -24% | -10% | 3313 | -28% | -18% | 17% of 3423 | +26954% |
