# Coin tracker

Updated 2026-12-15 16:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 11337 (each once, at first sight)
- Scam filter: 8159 pass, 3178 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3491 | 3486 | -14% | -2% | 3468 | -25% | -10% | 3373 | -29% | -19% | 18% of 3486 | +26326% |
| soltracker | 6827 | 6804 | -19% | -51% | 6708 | -32% | -61% | 6334 | -36% | -65% | 16% of 6808 | +105% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 11337 | 11305 | -16% | -34% | 11191 | -29% | -54% | 10724 | -33% | -60% | 18% of 11313 | +8225% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3178 | 3167 | -11% | -18% | 3120 | -38% | -58% | 2959 | -39% | -63% | 23% of 3168 | +29288% |
| pass | 8159 | 8138 | -19% | -37% | 8071 | -26% | -54% | 7765 | -31% | -59% | 16% of 8145 | +81% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 8004 | 7978 | -20% | -51% | 7875 | -33% | -61% | 7480 | -37% | -65% | 17% of 7983 | +100% |
| yes | 3333 | 3327 | -8% | -1% | 3316 | -20% | -5% | 3244 | -24% | -11% | 21% of 3330 | +27527% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7820 | 7793 | -17% | -46% | 7697 | -31% | -58% | 7325 | -36% | -63% | 18% of 7801 | +99% |
| yes | 3491 | 3486 | -14% | -2% | 3468 | -25% | -10% | 3373 | -29% | -19% | 18% of 3486 | +26326% |
