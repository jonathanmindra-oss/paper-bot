# Coin tracker

Updated 2026-12-19 06:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 13527 (each once, at first sight)
- Scam filter: 9597 pass, 3930 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3929 | 3925 | -16% | -3% | 3897 | -27% | -15% | 3818 | -32% | -26% | 19% of 3925 | +23437% |
| soltracker | 8603 | 8586 | -19% | -51% | 8553 | -31% | -60% | 8141 | -36% | -65% | 16% of 8593 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 13527 | 13502 | -17% | -38% | 13441 | -29% | -56% | 12958 | -35% | -61% | 18% of 13513 | +6866% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3930 | 3923 | -13% | -29% | 3903 | -39% | -60% | 3733 | -41% | -65% | 23% of 3927 | +23429% |
| pass | 9597 | 9579 | -19% | -40% | 9538 | -25% | -55% | 9225 | -32% | -60% | 16% of 9586 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9889 | 9870 | -20% | -51% | 9826 | -32% | -61% | 9394 | -38% | -65% | 17% of 9878 | +102% |
| yes | 3638 | 3632 | -9% | -1% | 3615 | -22% | -6% | 3564 | -26% | -13% | 22% of 3635 | +25257% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9572 | 9551 | -18% | -48% | 9518 | -30% | -59% | 9114 | -36% | -63% | 18% of 9562 | +102% |
| yes | 3929 | 3925 | -16% | -3% | 3897 | -27% | -15% | 3818 | -32% | -26% | 19% of 3925 | +23437% |
