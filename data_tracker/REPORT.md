# Coin tracker

Updated 2026-12-18 23:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 13437 (each once, at first sight)
- Scam filter: 9533 pass, 3904 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3895 | 3889 | -16% | -3% | 3861 | -27% | -15% | 3791 | -31% | -26% | 19% of 3889 | +23655% |
| soltracker | 8547 | 8507 | -19% | -51% | 8383 | -31% | -61% | 8013 | -36% | -65% | 16% of 8514 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 13437 | 13388 | -17% | -38% | 13240 | -29% | -56% | 12803 | -34% | -61% | 18% of 13399 | +6969% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3904 | 3887 | -13% | -29% | 3830 | -39% | -60% | 3683 | -41% | -65% | 23% of 3891 | +23874% |
| pass | 9533 | 9501 | -19% | -40% | 9410 | -25% | -55% | 9120 | -31% | -60% | 16% of 9508 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9820 | 9779 | -20% | -51% | 9652 | -32% | -61% | 9258 | -37% | -65% | 17% of 9787 | +102% |
| yes | 3617 | 3609 | -9% | -1% | 3588 | -22% | -6% | 3545 | -26% | -13% | 22% of 3612 | +25446% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9516 | 9473 | -18% | -48% | 9353 | -30% | -59% | 8986 | -36% | -63% | 18% of 9484 | +102% |
| yes | 3895 | 3889 | -16% | -3% | 3861 | -27% | -15% | 3791 | -31% | -26% | 19% of 3889 | +23655% |
