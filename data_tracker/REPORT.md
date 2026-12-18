# Coin tracker

Updated 2026-12-18 02:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 12876 (each once, at first sight)
- Scam filter: 9172 pass, 3704 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3805 | 3796 | -16% | -3% | 3753 | -27% | -14% | 3681 | -31% | -24% | 19% of 3796 | +24333% |
| soltracker | 8068 | 8039 | -19% | -51% | 7924 | -30% | -61% | 7559 | -36% | -65% | 16% of 8046 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 12876 | 12834 | -17% | -38% | 12678 | -29% | -56% | 12246 | -34% | -61% | 18% of 12845 | +7274% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3704 | 3692 | -12% | -28% | 3654 | -38% | -60% | 3505 | -41% | -65% | 23% of 3696 | +25020% |
| pass | 9172 | 9142 | -19% | -40% | 9024 | -25% | -55% | 8741 | -31% | -60% | 16% of 9149 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9318 | 9284 | -20% | -51% | 9164 | -31% | -61% | 8784 | -37% | -65% | 17% of 9292 | +103% |
| yes | 3558 | 3550 | -10% | -1% | 3514 | -21% | -6% | 3462 | -26% | -12% | 22% of 3553 | +25979% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9045 | 9012 | -17% | -48% | 8899 | -29% | -59% | 8539 | -35% | -63% | 18% of 9023 | +103% |
| yes | 3805 | 3796 | -16% | -3% | 3753 | -27% | -14% | 3681 | -31% | -24% | 19% of 3796 | +24333% |
