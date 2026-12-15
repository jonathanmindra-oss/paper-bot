# Coin tracker

Updated 2026-12-15 00:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 10980 (each once, at first sight)
- Scam filter: 7933 pass, 3047 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3424 | 3420 | -14% | -2% | 3385 | -24% | -9% | 3312 | -28% | -18% | 18% of 3420 | +26970% |
| soltracker | 6536 | 6512 | -19% | -51% | 6361 | -31% | -60% | 6037 | -37% | -65% | 16% of 6515 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 10980 | 10948 | -16% | -33% | 10763 | -28% | -54% | 10368 | -34% | -60% | 18% of 10955 | +8549% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3047 | 3033 | -11% | -16% | 2971 | -37% | -56% | 2813 | -39% | -63% | 23% of 3034 | +30753% |
| pass | 7933 | 7915 | -18% | -36% | 7792 | -25% | -53% | 7555 | -32% | -59% | 16% of 7921 | +82% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7694 | 7669 | -20% | -50% | 7512 | -32% | -61% | 7169 | -38% | -65% | 17% of 7673 | +101% |
| yes | 3286 | 3279 | -8% | -1% | 3251 | -19% | -4% | 3199 | -24% | -10% | 21% of 3282 | +28075% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7530 | 7502 | -17% | -46% | 7352 | -30% | -58% | 7030 | -36% | -63% | 19% of 7509 | +101% |
| yes | 3424 | 3420 | -14% | -2% | 3385 | -24% | -9% | 3312 | -28% | -18% | 18% of 3420 | +26970% |
