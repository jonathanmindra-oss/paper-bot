# Coin tracker

Updated 2026-12-18 21:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 13345 (each once, at first sight)
- Scam filter: 9472 pass, 3873 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3879 | 3871 | -16% | -3% | 3849 | -27% | -15% | 3757 | -31% | -26% | 19% of 3871 | +23729% |
| soltracker | 8470 | 8438 | -19% | -51% | 8306 | -31% | -61% | 7936 | -36% | -65% | 16% of 8445 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 13345 | 13302 | -17% | -38% | 13151 | -29% | -56% | 12694 | -34% | -61% | 18% of 13313 | +7015% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3873 | 3851 | -12% | -29% | 3803 | -39% | -60% | 3659 | -41% | -65% | 23% of 3855 | +24043% |
| pass | 9472 | 9451 | -19% | -40% | 9348 | -25% | -55% | 9035 | -32% | -60% | 16% of 9458 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9742 | 9707 | -20% | -51% | 9570 | -32% | -61% | 9178 | -38% | -65% | 17% of 9715 | +102% |
| yes | 3603 | 3595 | -9% | -1% | 3581 | -22% | -6% | 3516 | -26% | -13% | 22% of 3598 | +25496% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9440 | 9405 | -18% | -48% | 9276 | -30% | -59% | 8911 | -36% | -63% | 18% of 9416 | +102% |
| yes | 3879 | 3871 | -16% | -3% | 3849 | -27% | -15% | 3757 | -31% | -26% | 19% of 3871 | +23729% |
