# Coin tracker

Updated 2026-12-16 02:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 11645 (each once, at first sight)
- Scam filter: 8359 pass, 3286 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3568 | 3558 | -15% | -2% | 3509 | -25% | -11% | 3434 | -29% | -19% | 18% of 3558 | +26019% |
| soltracker | 7064 | 7036 | -18% | -51% | 6919 | -30% | -61% | 6568 | -37% | -65% | 16% of 7041 | +110% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 11645 | 11603 | -16% | -34% | 11442 | -28% | -55% | 11018 | -34% | -60% | 18% of 11612 | +8050% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3286 | 3275 | -10% | -19% | 3220 | -38% | -58% | 3059 | -40% | -63% | 23% of 3277 | +28384% |
| pass | 8359 | 8328 | -19% | -38% | 8222 | -24% | -54% | 7959 | -32% | -59% | 16% of 8335 | +84% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 8258 | 8227 | -19% | -51% | 8100 | -31% | -61% | 7728 | -38% | -65% | 17% of 8233 | +103% |
| yes | 3387 | 3376 | -9% | -1% | 3342 | -20% | -5% | 3290 | -24% | -11% | 21% of 3379 | +27313% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8051 | 8019 | -16% | -47% | 7907 | -29% | -58% | 7558 | -36% | -63% | 19% of 8028 | +103% |
| yes | 3568 | 3558 | -15% | -2% | 3509 | -25% | -11% | 3434 | -29% | -19% | 18% of 3558 | +26019% |
