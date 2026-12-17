# Coin tracker

Updated 2026-12-17 02:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 12254 (each once, at first sight)
- Scam filter: 8746 pass, 3508 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3681 | 3676 | -15% | -3% | 3637 | -26% | -12% | 3565 | -30% | -21% | 18% of 3676 | +25106% |
| soltracker | 7563 | 7545 | -18% | -51% | 7426 | -30% | -61% | 7061 | -35% | -65% | 16% of 7551 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 12254 | 12227 | -16% | -36% | 12070 | -28% | -55% | 11635 | -33% | -60% | 18% of 12237 | +7636% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3508 | 3500 | -10% | -24% | 3446 | -39% | -59% | 3284 | -41% | -64% | 23% of 3503 | +26529% |
| pass | 8746 | 8727 | -19% | -39% | 8624 | -24% | -54% | 8351 | -30% | -59% | 16% of 8734 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 8789 | 8769 | -19% | -51% | 8637 | -31% | -61% | 8253 | -36% | -65% | 17% of 8776 | +103% |
| yes | 3465 | 3458 | -9% | -1% | 3433 | -20% | -5% | 3382 | -25% | -12% | 22% of 3461 | +26591% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8547 | 8525 | -17% | -47% | 8407 | -29% | -59% | 8044 | -35% | -63% | 18% of 8535 | +103% |
| yes | 3681 | 3676 | -15% | -3% | 3637 | -26% | -12% | 3565 | -30% | -21% | 18% of 3676 | +25106% |
