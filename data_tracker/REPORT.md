# Coin tracker

Updated 2026-12-16 05:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 11712 (each once, at first sight)
- Scam filter: 8399 pass, 3313 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3580 | 3575 | -15% | -3% | 3541 | -25% | -11% | 3444 | -29% | -19% | 18% of 3575 | +25785% |
| soltracker | 7119 | 7096 | -18% | -51% | 6998 | -30% | -61% | 6625 | -37% | -65% | 16% of 7102 | +110% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 11712 | 11680 | -16% | -35% | 11549 | -28% | -55% | 11085 | -34% | -60% | 18% of 11690 | +7976% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3313 | 3301 | -10% | -20% | 3258 | -38% | -58% | 3081 | -40% | -64% | 23% of 3304 | +28055% |
| pass | 8399 | 8379 | -19% | -38% | 8291 | -24% | -54% | 8004 | -32% | -59% | 16% of 8386 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 8318 | 8293 | -19% | -51% | 8187 | -31% | -61% | 7784 | -38% | -65% | 17% of 8300 | +104% |
| yes | 3394 | 3387 | -9% | -1% | 3362 | -20% | -5% | 3301 | -24% | -11% | 21% of 3390 | +27151% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8106 | 8079 | -17% | -47% | 7982 | -29% | -58% | 7615 | -36% | -63% | 19% of 8089 | +104% |
| yes | 3580 | 3575 | -15% | -3% | 3541 | -25% | -11% | 3444 | -29% | -19% | 18% of 3575 | +25785% |
