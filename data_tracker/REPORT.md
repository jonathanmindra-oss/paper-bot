# Coin tracker

Updated 2026-12-17 09:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 12405 (each once, at first sight)
- Scam filter: 8839 pass, 3566 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3703 | 3701 | -15% | -3% | 3686 | -26% | -13% | 3590 | -30% | -21% | 19% of 3701 | +24774% |
| soltracker | 7695 | 7680 | -18% | -51% | 7588 | -30% | -61% | 7189 | -35% | -65% | 16% of 7686 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 12405 | 12385 | -16% | -36% | 12280 | -28% | -55% | 11788 | -33% | -61% | 18% of 12395 | +7507% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3566 | 3561 | -11% | -25% | 3521 | -38% | -60% | 3338 | -40% | -64% | 23% of 3564 | +25968% |
| pass | 8839 | 8824 | -19% | -39% | 8759 | -24% | -54% | 8450 | -30% | -59% | 16% of 8831 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 8923 | 8907 | -19% | -51% | 8813 | -31% | -61% | 8389 | -36% | -65% | 17% of 8914 | +103% |
| yes | 3482 | 3478 | -9% | -1% | 3467 | -21% | -5% | 3399 | -25% | -12% | 22% of 3481 | +26331% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8676 | 8658 | -17% | -47% | 8568 | -29% | -59% | 8172 | -34% | -63% | 18% of 8668 | +103% |
| yes | 3703 | 3701 | -15% | -3% | 3686 | -26% | -13% | 3590 | -30% | -21% | 19% of 3701 | +24774% |
