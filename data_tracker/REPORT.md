# Coin tracker

Updated 2026-12-18 19:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 13287 (each once, at first sight)
- Scam filter: 9441 pass, 3846 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3868 | 3863 | -16% | -3% | 3844 | -27% | -15% | 3750 | -31% | -25% | 19% of 3863 | +23759% |
| soltracker | 8422 | 8391 | -19% | -51% | 8262 | -31% | -61% | 7895 | -36% | -65% | 16% of 8398 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 13287 | 13250 | -17% | -38% | 13102 | -29% | -56% | 12646 | -34% | -61% | 18% of 13261 | +7041% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3846 | 3835 | -12% | -29% | 3779 | -39% | -60% | 3647 | -41% | -65% | 23% of 3839 | +24194% |
| pass | 9441 | 9415 | -19% | -40% | 9323 | -25% | -55% | 8999 | -31% | -60% | 16% of 9422 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9692 | 9660 | -20% | -51% | 9523 | -32% | -61% | 9134 | -37% | -65% | 17% of 9668 | +102% |
| yes | 3595 | 3590 | -9% | -1% | 3579 | -22% | -6% | 3512 | -26% | -13% | 22% of 3593 | +25510% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9393 | 9361 | -18% | -48% | 9232 | -30% | -59% | 8870 | -36% | -63% | 18% of 9372 | +102% |
| yes | 3868 | 3863 | -16% | -3% | 3844 | -27% | -15% | 3750 | -31% | -25% | 19% of 3863 | +23759% |
