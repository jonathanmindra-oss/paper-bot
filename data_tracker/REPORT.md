# Coin tracker

Updated 2026-12-15 19:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 11428 (each once, at first sight)
- Scam filter: 8210 pass, 3218 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3503 | 3501 | -15% | -2% | 3473 | -25% | -10% | 3391 | -29% | -19% | 18% of 3501 | +26288% |
| soltracker | 6906 | 6868 | -18% | -51% | 6756 | -32% | -61% | 6386 | -36% | -65% | 16% of 6872 | +105% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 11428 | 11384 | -16% | -34% | 11244 | -29% | -54% | 10794 | -33% | -60% | 18% of 11392 | +8187% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3218 | 3203 | -10% | -19% | 3142 | -38% | -58% | 2979 | -39% | -63% | 23% of 3204 | +29084% |
| pass | 8210 | 8181 | -19% | -37% | 8102 | -26% | -54% | 7815 | -31% | -59% | 16% of 8188 | +81% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 8086 | 8046 | -19% | -51% | 7925 | -33% | -61% | 7537 | -37% | -65% | 17% of 8051 | +100% |
| yes | 3342 | 3338 | -8% | -1% | 3319 | -20% | -5% | 3257 | -24% | -11% | 21% of 3341 | +27502% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7899 | 7857 | -17% | -47% | 7745 | -31% | -58% | 7377 | -36% | -63% | 18% of 7865 | +99% |
| yes | 3503 | 3501 | -15% | -2% | 3473 | -25% | -10% | 3391 | -29% | -19% | 18% of 3501 | +26288% |
