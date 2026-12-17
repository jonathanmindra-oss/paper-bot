# Coin tracker

Updated 2026-12-17 13:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 12472 (each once, at first sight)
- Scam filter: 8882 pass, 3590 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3710 | 3707 | -15% | -3% | 3695 | -26% | -13% | 3599 | -30% | -22% | 19% of 3707 | +24714% |
| soltracker | 7756 | 7737 | -18% | -51% | 7654 | -30% | -61% | 7233 | -35% | -65% | 16% of 7744 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 12472 | 12446 | -16% | -36% | 12354 | -28% | -55% | 11840 | -33% | -61% | 18% of 12457 | +7463% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3590 | 3584 | -11% | -25% | 3549 | -38% | -60% | 3361 | -40% | -64% | 23% of 3588 | +25764% |
| pass | 8882 | 8862 | -19% | -39% | 8805 | -24% | -54% | 8479 | -30% | -59% | 16% of 8869 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 8985 | 8964 | -19% | -51% | 8880 | -31% | -61% | 8435 | -36% | -65% | 17% of 8972 | +103% |
| yes | 3487 | 3482 | -9% | -1% | 3474 | -21% | -5% | 3405 | -25% | -12% | 22% of 3485 | +26278% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8736 | 8713 | -17% | -47% | 8633 | -29% | -59% | 8215 | -35% | -63% | 18% of 8724 | +103% |
| yes | 3710 | 3707 | -15% | -3% | 3695 | -26% | -13% | 3599 | -30% | -22% | 19% of 3707 | +24714% |
