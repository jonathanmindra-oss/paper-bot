# Coin tracker

Updated 2026-12-16 15:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 11925 (each once, at first sight)
- Scam filter: 8534 pass, 3391 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3613 | 3607 | -15% | -3% | 3590 | -25% | -12% | 3483 | -29% | -20% | 18% of 3607 | +25434% |
| soltracker | 7300 | 7271 | -18% | -51% | 7180 | -29% | -61% | 6798 | -37% | -65% | 16% of 7277 | +110% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 11925 | 11886 | -16% | -35% | 11779 | -27% | -55% | 11296 | -34% | -60% | 18% of 11896 | +7823% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3391 | 3375 | -10% | -21% | 3333 | -38% | -59% | 3162 | -40% | -64% | 23% of 3378 | +27426% |
| pass | 8534 | 8511 | -19% | -38% | 8446 | -23% | -54% | 8134 | -32% | -59% | 16% of 8518 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 8507 | 8475 | -19% | -51% | 8380 | -30% | -61% | 7971 | -38% | -65% | 17% of 8482 | +104% |
| yes | 3418 | 3411 | -9% | -1% | 3399 | -20% | -5% | 3325 | -25% | -11% | 21% of 3414 | +26856% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8286 | 8253 | -17% | -47% | 8163 | -28% | -58% | 7787 | -37% | -63% | 19% of 8263 | +104% |
| yes | 3613 | 3607 | -15% | -3% | 3590 | -25% | -12% | 3483 | -29% | -20% | 18% of 3607 | +25434% |
