# Coin tracker

Updated 2026-12-15 17:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 11373 (each once, at first sight)
- Scam filter: 8178 pass, 3195 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3494 | 3491 | -14% | -2% | 3470 | -25% | -10% | 3381 | -29% | -19% | 18% of 3491 | +26311% |
| soltracker | 6860 | 6823 | -19% | -51% | 6728 | -32% | -61% | 6343 | -36% | -65% | 16% of 6827 | +105% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 11373 | 11329 | -16% | -34% | 11213 | -29% | -54% | 10741 | -33% | -60% | 18% of 11337 | +8209% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3195 | 3177 | -11% | -18% | 3128 | -38% | -58% | 2964 | -39% | -63% | 23% of 3178 | +29214% |
| pass | 8178 | 8152 | -19% | -37% | 8085 | -26% | -54% | 7777 | -31% | -59% | 16% of 8159 | +81% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 8039 | 7999 | -20% | -51% | 7896 | -33% | -61% | 7492 | -37% | -65% | 17% of 8004 | +100% |
| yes | 3334 | 3330 | -8% | -1% | 3317 | -20% | -5% | 3249 | -24% | -11% | 21% of 3333 | +27518% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7853 | 7812 | -17% | -46% | 7717 | -31% | -58% | 7334 | -36% | -63% | 18% of 7820 | +99% |
| yes | 3494 | 3491 | -14% | -2% | 3470 | -25% | -10% | 3381 | -29% | -19% | 18% of 3491 | +26311% |
