# Coin tracker

Updated 2026-12-19 05:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 13512 (each once, at first sight)
- Scam filter: 9585 pass, 3927 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3924 | 3919 | -16% | -3% | 3892 | -27% | -15% | 3815 | -32% | -26% | 19% of 3919 | +23467% |
| soltracker | 8593 | 8585 | -19% | -51% | 8523 | -31% | -60% | 8120 | -36% | -65% | 16% of 8592 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 13512 | 13495 | -17% | -38% | 13406 | -29% | -56% | 12934 | -34% | -61% | 18% of 13506 | +6883% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3927 | 3920 | -13% | -29% | 3892 | -39% | -60% | 3724 | -41% | -65% | 23% of 3924 | +23495% |
| pass | 9585 | 9575 | -19% | -40% | 9514 | -25% | -55% | 9210 | -32% | -60% | 16% of 9582 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9878 | 9867 | -20% | -51% | 9795 | -32% | -61% | 9372 | -38% | -65% | 17% of 9875 | +102% |
| yes | 3634 | 3628 | -9% | -1% | 3611 | -22% | -6% | 3562 | -26% | -13% | 22% of 3631 | +25285% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9562 | 9550 | -18% | -48% | 9488 | -30% | -59% | 9093 | -36% | -63% | 18% of 9561 | +102% |
| yes | 3924 | 3919 | -16% | -3% | 3892 | -27% | -15% | 3815 | -32% | -26% | 19% of 3919 | +23467% |
