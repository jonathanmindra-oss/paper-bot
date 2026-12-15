# Coin tracker

Updated 2026-12-15 13:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 11269 (each once, at first sight)
- Scam filter: 8121 pass, 3148 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3476 | 3473 | -14% | -2% | 3459 | -25% | -10% | 3354 | -29% | -18% | 18% of 3473 | +26395% |
| soltracker | 6774 | 6754 | -19% | -51% | 6664 | -32% | -61% | 6271 | -36% | -65% | 16% of 6758 | +106% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 11269 | 11242 | -16% | -33% | 11138 | -29% | -54% | 10642 | -33% | -60% | 18% of 11250 | +8264% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3148 | 3142 | -11% | -18% | 3103 | -38% | -57% | 2927 | -39% | -63% | 23% of 3143 | +29448% |
| pass | 8121 | 8100 | -19% | -37% | 8035 | -26% | -54% | 7715 | -31% | -59% | 16% of 8107 | +81% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7945 | 7923 | -20% | -51% | 7828 | -33% | -61% | 7413 | -37% | -65% | 17% of 7928 | +100% |
| yes | 3324 | 3319 | -8% | -1% | 3310 | -20% | -5% | 3229 | -24% | -11% | 21% of 3322 | +27576% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7767 | 7743 | -17% | -46% | 7653 | -31% | -58% | 7262 | -36% | -63% | 18% of 7751 | +99% |
| yes | 3476 | 3473 | -14% | -2% | 3459 | -25% | -10% | 3354 | -29% | -18% | 18% of 3473 | +26395% |
