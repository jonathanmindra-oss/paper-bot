# Coin tracker

Updated 2026-12-16 21:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 12130 (each once, at first sight)
- Scam filter: 8665 pass, 3465 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3651 | 3643 | -15% | -3% | 3614 | -25% | -12% | 3528 | -30% | -21% | 18% of 3643 | +25266% |
| soltracker | 7468 | 7433 | -18% | -51% | 7296 | -29% | -61% | 6953 | -36% | -65% | 16% of 7439 | +110% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 12130 | 12083 | -16% | -36% | 11918 | -28% | -55% | 11493 | -34% | -60% | 18% of 12093 | +7732% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3465 | 3450 | -11% | -22% | 3389 | -38% | -59% | 3237 | -40% | -64% | 23% of 3453 | +26974% |
| pass | 8665 | 8633 | -19% | -39% | 8529 | -23% | -54% | 8256 | -31% | -59% | 16% of 8640 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 8684 | 8645 | -19% | -51% | 8502 | -31% | -61% | 8140 | -37% | -65% | 17% of 8652 | +104% |
| yes | 3446 | 3438 | -9% | -1% | 3416 | -20% | -5% | 3353 | -25% | -11% | 21% of 3441 | +26723% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8453 | 8414 | -17% | -47% | 8278 | -29% | -59% | 7939 | -35% | -63% | 19% of 8424 | +103% |
| yes | 3651 | 3643 | -15% | -3% | 3614 | -25% | -12% | 3528 | -30% | -21% | 18% of 3643 | +25266% |
