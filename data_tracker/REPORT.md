# Coin tracker

Updated 2026-12-17 02:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 12271 (each once, at first sight)
- Scam filter: 8755 pass, 3516 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3683 | 3678 | -15% | -3% | 3640 | -26% | -12% | 3570 | -30% | -21% | 18% of 3678 | +25086% |
| soltracker | 7578 | 7548 | -18% | -51% | 7426 | -30% | -61% | 7068 | -35% | -65% | 16% of 7554 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 12271 | 12232 | -16% | -36% | 12073 | -28% | -55% | 11647 | -33% | -60% | 18% of 12242 | +7634% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3516 | 3501 | -10% | -24% | 3446 | -39% | -59% | 3286 | -41% | -64% | 23% of 3504 | +26529% |
| pass | 8755 | 8731 | -19% | -39% | 8627 | -24% | -54% | 8361 | -30% | -59% | 16% of 8738 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 8804 | 8772 | -19% | -51% | 8638 | -31% | -61% | 8262 | -36% | -65% | 17% of 8779 | +103% |
| yes | 3467 | 3460 | -9% | -1% | 3435 | -20% | -5% | 3385 | -25% | -12% | 22% of 3463 | +26576% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8562 | 8528 | -17% | -47% | 8407 | -29% | -59% | 8051 | -35% | -63% | 18% of 8538 | +103% |
| yes | 3683 | 3678 | -15% | -3% | 3640 | -26% | -12% | 3570 | -30% | -21% | 18% of 3678 | +25086% |
