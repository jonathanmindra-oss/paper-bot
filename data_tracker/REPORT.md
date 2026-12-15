# Coin tracker

Updated 2026-12-15 10:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 11190 (each once, at first sight)
- Scam filter: 8072 pass, 3118 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3466 | 3464 | -14% | -2% | 3441 | -25% | -10% | 3339 | -28% | -18% | 18% of 3464 | +26532% |
| soltracker | 6705 | 6681 | -19% | -51% | 6612 | -32% | -61% | 6224 | -36% | -65% | 16% of 6685 | +106% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 11190 | 11160 | -17% | -33% | 11069 | -29% | -54% | 10580 | -33% | -60% | 18% of 11168 | +8315% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3118 | 3112 | -11% | -17% | 3079 | -37% | -57% | 2905 | -39% | -63% | 23% of 3113 | +29677% |
| pass | 8072 | 8048 | -19% | -37% | 7990 | -25% | -54% | 7675 | -31% | -59% | 16% of 8055 | +81% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7872 | 7846 | -20% | -51% | 7772 | -33% | -61% | 7363 | -37% | -65% | 17% of 7851 | +100% |
| yes | 3318 | 3314 | -8% | -1% | 3297 | -20% | -5% | 3217 | -24% | -11% | 21% of 3317 | +27685% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7698 | 7670 | -17% | -46% | 7602 | -31% | -58% | 7215 | -35% | -63% | 19% of 7678 | +100% |
| yes | 3466 | 3464 | -14% | -2% | 3441 | -25% | -10% | 3339 | -28% | -18% | 18% of 3464 | +26532% |
