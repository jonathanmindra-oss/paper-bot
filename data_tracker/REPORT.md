# Coin tracker

Updated 2026-12-17 02:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 12271 (each once, at first sight)
- Scam filter: 8755 pass, 3516 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3683 | 3679 | -15% | -3% | 3643 | -26% | -12% | 3571 | -30% | -21% | 18% of 3679 | +25065% |
| soltracker | 7578 | 7548 | -18% | -51% | 7435 | -30% | -61% | 7068 | -35% | -65% | 16% of 7554 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 12271 | 12233 | -16% | -36% | 12085 | -28% | -55% | 11648 | -33% | -60% | 18% of 12243 | +7626% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3516 | 3501 | -10% | -24% | 3450 | -39% | -60% | 3286 | -41% | -64% | 23% of 3504 | +26498% |
| pass | 8755 | 8732 | -19% | -39% | 8635 | -24% | -54% | 8362 | -30% | -59% | 16% of 8739 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 8804 | 8772 | -19% | -51% | 8647 | -31% | -61% | 8263 | -36% | -65% | 17% of 8779 | +103% |
| yes | 3467 | 3461 | -9% | -1% | 3438 | -20% | -5% | 3385 | -25% | -12% | 22% of 3464 | +26553% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8562 | 8528 | -17% | -47% | 8416 | -29% | -59% | 8051 | -35% | -63% | 18% of 8538 | +103% |
| yes | 3683 | 3679 | -15% | -3% | 3643 | -26% | -12% | 3571 | -30% | -21% | 18% of 3679 | +25065% |
