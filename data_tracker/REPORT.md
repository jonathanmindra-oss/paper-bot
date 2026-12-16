# Coin tracker

Updated 2026-12-16 16:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 11955 (each once, at first sight)
- Scam filter: 8554 pass, 3401 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3616 | 3612 | -15% | -3% | 3591 | -25% | -12% | 3488 | -29% | -20% | 18% of 3612 | +25427% |
| soltracker | 7327 | 7294 | -18% | -51% | 7196 | -29% | -61% | 6814 | -37% | -65% | 16% of 7300 | +110% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 11955 | 11914 | -16% | -35% | 11796 | -27% | -55% | 11317 | -34% | -60% | 18% of 11924 | +7811% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3401 | 3388 | -10% | -22% | 3342 | -38% | -59% | 3172 | -40% | -64% | 23% of 3391 | +27352% |
| pass | 8554 | 8526 | -19% | -38% | 8454 | -23% | -54% | 8145 | -32% | -59% | 16% of 8533 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 8535 | 8500 | -19% | -51% | 8397 | -30% | -61% | 7989 | -38% | -65% | 17% of 8507 | +104% |
| yes | 3420 | 3414 | -9% | -1% | 3399 | -20% | -5% | 3328 | -25% | -11% | 21% of 3417 | +26856% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8313 | 8276 | -17% | -47% | 8179 | -28% | -59% | 7803 | -37% | -63% | 19% of 8286 | +104% |
| yes | 3616 | 3612 | -15% | -3% | 3591 | -25% | -12% | 3488 | -29% | -20% | 18% of 3612 | +25427% |
