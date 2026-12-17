# Coin tracker

Updated 2026-12-17 03:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 12288 (each once, at first sight)
- Scam filter: 8764 pass, 3524 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3686 | 3682 | -15% | -3% | 3648 | -26% | -12% | 3573 | -30% | -21% | 19% of 3682 | +25031% |
| soltracker | 7592 | 7557 | -18% | -51% | 7451 | -30% | -61% | 7089 | -35% | -65% | 16% of 7563 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 12288 | 12245 | -16% | -36% | 12106 | -28% | -55% | 11671 | -33% | -60% | 18% of 12255 | +7614% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3524 | 3505 | -11% | -24% | 3455 | -38% | -59% | 3298 | -40% | -64% | 23% of 3508 | +26461% |
| pass | 8764 | 8740 | -19% | -39% | 8651 | -24% | -54% | 8373 | -30% | -59% | 16% of 8747 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 8818 | 8782 | -19% | -51% | 8666 | -31% | -61% | 8285 | -36% | -65% | 17% of 8789 | +103% |
| yes | 3470 | 3463 | -9% | -1% | 3440 | -20% | -5% | 3386 | -25% | -12% | 22% of 3466 | +26538% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8576 | 8537 | -17% | -47% | 8432 | -29% | -59% | 8072 | -34% | -63% | 18% of 8547 | +103% |
| yes | 3686 | 3682 | -15% | -3% | 3648 | -26% | -12% | 3573 | -30% | -21% | 19% of 3682 | +25031% |
