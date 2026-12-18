# Coin tracker

Updated 2026-12-18 06:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 12977 (each once, at first sight)
- Scam filter: 9235 pass, 3742 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3821 | 3817 | -16% | -3% | 3795 | -27% | -14% | 3695 | -31% | -24% | 19% of 3817 | +24064% |
| soltracker | 8153 | 8125 | -19% | -51% | 8023 | -30% | -61% | 7644 | -36% | -65% | 16% of 8132 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 12977 | 12941 | -17% | -38% | 12817 | -29% | -56% | 12344 | -34% | -61% | 18% of 12952 | +7196% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3742 | 3727 | -12% | -28% | 3685 | -39% | -60% | 3547 | -41% | -65% | 23% of 3731 | +24810% |
| pass | 9235 | 9214 | -19% | -40% | 9132 | -25% | -55% | 8797 | -31% | -60% | 16% of 9221 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9407 | 9378 | -20% | -51% | 9268 | -31% | -61% | 8870 | -37% | -65% | 17% of 9386 | +103% |
| yes | 3570 | 3563 | -10% | -1% | 3549 | -22% | -6% | 3474 | -26% | -12% | 22% of 3566 | +25724% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9130 | 9098 | -17% | -48% | 8996 | -29% | -59% | 8623 | -35% | -63% | 18% of 9109 | +103% |
| yes | 3821 | 3817 | -16% | -3% | 3795 | -27% | -14% | 3695 | -31% | -24% | 19% of 3817 | +24064% |
