# Coin tracker

Updated 2026-12-19 04:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 13506 (each once, at first sight)
- Scam filter: 9582 pass, 3924 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3919 | 3914 | -16% | -3% | 3885 | -27% | -15% | 3814 | -32% | -26% | 19% of 3914 | +23509% |
| soltracker | 8592 | 8581 | -19% | -51% | 8495 | -31% | -60% | 8104 | -36% | -65% | 16% of 8588 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 13506 | 13486 | -17% | -38% | 13372 | -29% | -56% | 12917 | -34% | -61% | 18% of 13497 | +6901% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3924 | 3920 | -13% | -29% | 3878 | -39% | -60% | 3719 | -41% | -65% | 23% of 3924 | +23580% |
| pass | 9582 | 9566 | -19% | -40% | 9494 | -25% | -55% | 9198 | -32% | -60% | 16% of 9573 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9875 | 9860 | -20% | -51% | 9767 | -32% | -61% | 9356 | -38% | -65% | 17% of 9868 | +102% |
| yes | 3631 | 3626 | -9% | -1% | 3605 | -22% | -6% | 3561 | -26% | -13% | 22% of 3629 | +25327% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9561 | 9546 | -18% | -48% | 9461 | -30% | -59% | 9077 | -36% | -63% | 18% of 9557 | +102% |
| yes | 3919 | 3914 | -16% | -3% | 3885 | -27% | -15% | 3814 | -32% | -26% | 19% of 3914 | +23509% |
