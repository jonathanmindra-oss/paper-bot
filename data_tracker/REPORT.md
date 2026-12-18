# Coin tracker

Updated 2026-12-18 07:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 13006 (each once, at first sight)
- Scam filter: 9254 pass, 3752 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3827 | 3821 | -16% | -3% | 3800 | -27% | -14% | 3698 | -31% | -24% | 19% of 3821 | +24032% |
| soltracker | 8178 | 8146 | -19% | -51% | 8053 | -30% | -61% | 7663 | -36% | -65% | 16% of 8153 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 13006 | 12966 | -17% | -38% | 12852 | -29% | -56% | 12366 | -34% | -61% | 18% of 12977 | +7176% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3752 | 3738 | -12% | -28% | 3697 | -39% | -60% | 3552 | -41% | -65% | 23% of 3742 | +24730% |
| pass | 9254 | 9228 | -19% | -40% | 9155 | -25% | -55% | 8814 | -31% | -60% | 16% of 9235 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9433 | 9399 | -20% | -51% | 9299 | -31% | -61% | 8890 | -37% | -65% | 17% of 9407 | +103% |
| yes | 3573 | 3567 | -10% | -1% | 3553 | -22% | -6% | 3476 | -26% | -12% | 22% of 3570 | +25695% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9153 | 9119 | -17% | -48% | 9026 | -29% | -59% | 8642 | -35% | -63% | 18% of 9130 | +103% |
| yes | 3827 | 3821 | -16% | -3% | 3800 | -27% | -14% | 3698 | -31% | -24% | 19% of 3821 | +24032% |
