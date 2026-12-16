# Coin tracker

Updated 2026-12-16 21:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 12114 (each once, at first sight)
- Scam filter: 8656 pass, 3458 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3648 | 3640 | -15% | -3% | 3613 | -25% | -12% | 3525 | -30% | -21% | 18% of 3640 | +25273% |
| soltracker | 7455 | 7424 | -18% | -51% | 7296 | -29% | -61% | 6941 | -36% | -65% | 16% of 7430 | +110% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 12114 | 12071 | -16% | -36% | 11917 | -28% | -55% | 11479 | -34% | -60% | 18% of 12081 | +7733% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3458 | 3446 | -11% | -22% | 3388 | -38% | -59% | 3233 | -40% | -64% | 23% of 3449 | +26982% |
| pass | 8656 | 8625 | -19% | -39% | 8529 | -23% | -54% | 8246 | -31% | -59% | 16% of 8632 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 8671 | 8636 | -19% | -51% | 8502 | -31% | -61% | 8128 | -37% | -65% | 17% of 8643 | +104% |
| yes | 3443 | 3435 | -9% | -1% | 3415 | -20% | -5% | 3351 | -25% | -11% | 21% of 3438 | +26731% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8440 | 8405 | -17% | -47% | 8278 | -29% | -59% | 7928 | -35% | -63% | 19% of 8415 | +103% |
| yes | 3648 | 3640 | -15% | -3% | 3613 | -25% | -12% | 3525 | -30% | -21% | 18% of 3640 | +25273% |
