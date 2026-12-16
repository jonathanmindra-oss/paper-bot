# Coin tracker

Updated 2026-12-16 11:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 11819 (each once, at first sight)
- Scam filter: 8470 pass, 3349 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3593 | 3591 | -15% | -3% | 3580 | -25% | -12% | 3469 | -29% | -20% | 18% of 3591 | +25505% |
| soltracker | 7214 | 7194 | -18% | -51% | 7115 | -29% | -61% | 6719 | -37% | -65% | 16% of 7200 | +111% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 11819 | 11794 | -16% | -35% | 11704 | -27% | -55% | 11203 | -34% | -60% | 18% of 11804 | +7872% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3349 | 3342 | -10% | -21% | 3310 | -38% | -58% | 3125 | -40% | -64% | 23% of 3345 | +27616% |
| pass | 8470 | 8452 | -19% | -38% | 8394 | -23% | -54% | 8078 | -32% | -59% | 16% of 8459 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 8416 | 8395 | -19% | -51% | 8313 | -30% | -61% | 7886 | -38% | -65% | 17% of 8402 | +104% |
| yes | 3403 | 3399 | -9% | -1% | 3391 | -20% | -5% | 3317 | -25% | -11% | 21% of 3402 | +26920% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8200 | 8177 | -17% | -47% | 8098 | -28% | -58% | 7708 | -36% | -63% | 19% of 8187 | +104% |
| yes | 3593 | 3591 | -15% | -3% | 3580 | -25% | -12% | 3469 | -29% | -20% | 18% of 3591 | +25505% |
