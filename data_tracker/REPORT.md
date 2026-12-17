# Coin tracker

Updated 2026-12-17 06:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 12362 (each once, at first sight)
- Scam filter: 8810 pass, 3552 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3695 | 3693 | -15% | -3% | 3675 | -26% | -13% | 3581 | -30% | -21% | 19% of 3693 | +24848% |
| soltracker | 7658 | 7632 | -18% | -51% | 7531 | -30% | -61% | 7141 | -35% | -65% | 16% of 7638 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 12362 | 12331 | -16% | -36% | 12212 | -28% | -55% | 11731 | -33% | -60% | 18% of 12341 | +7548% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3552 | 3542 | -11% | -25% | 3491 | -38% | -60% | 3317 | -40% | -64% | 23% of 3545 | +26190% |
| pass | 8810 | 8789 | -19% | -39% | 8721 | -24% | -54% | 8414 | -30% | -59% | 16% of 8796 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 8885 | 8858 | -19% | -51% | 8756 | -31% | -61% | 8339 | -36% | -65% | 17% of 8865 | +103% |
| yes | 3477 | 3473 | -9% | -1% | 3456 | -21% | -5% | 3392 | -25% | -12% | 22% of 3476 | +26415% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8641 | 8612 | -17% | -47% | 8511 | -29% | -59% | 8124 | -34% | -63% | 18% of 8622 | +103% |
| yes | 3695 | 3693 | -15% | -3% | 3675 | -26% | -13% | 3581 | -30% | -21% | 19% of 3693 | +24848% |
