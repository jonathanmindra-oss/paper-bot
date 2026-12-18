# Coin tracker

Updated 2026-12-18 07:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 12993 (each once, at first sight)
- Scam filter: 9243 pass, 3750 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3825 | 3821 | -16% | -3% | 3798 | -27% | -14% | 3697 | -31% | -24% | 19% of 3821 | +24045% |
| soltracker | 8166 | 8146 | -19% | -51% | 8041 | -30% | -61% | 7663 | -36% | -65% | 16% of 8153 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 12993 | 12966 | -17% | -38% | 12838 | -29% | -56% | 12365 | -34% | -61% | 18% of 12977 | +7184% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3750 | 3738 | -12% | -28% | 3693 | -39% | -60% | 3552 | -41% | -65% | 23% of 3742 | +24756% |
| pass | 9243 | 9228 | -19% | -40% | 9145 | -25% | -55% | 8813 | -31% | -60% | 16% of 9235 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9421 | 9399 | -20% | -51% | 9287 | -31% | -61% | 8890 | -37% | -65% | 17% of 9407 | +103% |
| yes | 3572 | 3567 | -10% | -1% | 3551 | -22% | -6% | 3475 | -26% | -12% | 22% of 3570 | +25710% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9142 | 9119 | -17% | -48% | 9014 | -29% | -59% | 8642 | -35% | -63% | 18% of 9130 | +103% |
| yes | 3825 | 3821 | -16% | -3% | 3798 | -27% | -14% | 3697 | -31% | -24% | 19% of 3821 | +24045% |
