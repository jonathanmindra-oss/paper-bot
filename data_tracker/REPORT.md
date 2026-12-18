# Coin tracker

Updated 2026-12-18 03:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 12921 (each once, at first sight)
- Scam filter: 9200 pass, 3721 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3810 | 3807 | -16% | -3% | 3767 | -27% | -14% | 3687 | -31% | -24% | 19% of 3807 | +24242% |
| soltracker | 8108 | 8076 | -19% | -51% | 7949 | -30% | -61% | 7599 | -36% | -65% | 16% of 8083 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 12921 | 12882 | -17% | -38% | 12717 | -29% | -56% | 12292 | -34% | -61% | 18% of 12893 | +7252% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3721 | 3708 | -12% | -28% | 3661 | -39% | -60% | 3526 | -41% | -64% | 23% of 3712 | +24972% |
| pass | 9200 | 9174 | -19% | -40% | 9056 | -25% | -55% | 8766 | -31% | -60% | 16% of 9181 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9358 | 9325 | -20% | -51% | 9193 | -31% | -61% | 8824 | -37% | -65% | 17% of 9333 | +103% |
| yes | 3563 | 3557 | -10% | -1% | 3524 | -21% | -6% | 3468 | -26% | -12% | 22% of 3560 | +25906% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9085 | 9049 | -17% | -48% | 8924 | -29% | -59% | 8579 | -35% | -63% | 18% of 9060 | +103% |
| yes | 3810 | 3807 | -16% | -3% | 3767 | -27% | -14% | 3687 | -31% | -24% | 19% of 3807 | +24242% |
