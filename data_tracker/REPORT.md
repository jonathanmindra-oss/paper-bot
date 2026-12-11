# Coin tracker

Updated 2026-12-11 17:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 9046 (each once, at first sight)
- Scam filter: 6663 pass, 2383 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3034 | 3027 | -14% | -2% | 3006 | -22% | -7% | 2870 | -25% | -12% | 16% of 3027 | +30361% |
| soltracker | 4974 | 4951 | -17% | -49% | 4858 | -29% | -60% | 4493 | -33% | -64% | 15% of 4954 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 9046 | 9012 | -15% | -25% | 8898 | -26% | -51% | 8408 | -30% | -57% | 18% of 9019 | +10320% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2383 | 2376 | -7% | -6% | 2345 | -33% | -47% | 2228 | -34% | -57% | 22% of 2377 | +38929% |
| pass | 6663 | 6636 | -17% | -32% | 6553 | -24% | -51% | 6180 | -29% | -57% | 16% of 6642 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6050 | 6024 | -18% | -49% | 5923 | -30% | -60% | 5521 | -34% | -65% | 17% of 6028 | +101% |
| yes | 2996 | 2988 | -8% | -1% | 2975 | -18% | -4% | 2887 | -22% | -9% | 20% of 2991 | +30672% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 5986 | 5959 | -15% | -42% | 5866 | -28% | -57% | 5512 | -33% | -62% | 19% of 5966 | +100% |
| yes | 3034 | 3027 | -14% | -2% | 3006 | -22% | -7% | 2870 | -25% | -12% | 16% of 3027 | +30361% |
