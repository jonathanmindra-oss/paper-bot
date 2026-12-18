# Coin tracker

Updated 2026-12-18 08:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 13006 (each once, at first sight)
- Scam filter: 9254 pass, 3752 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3827 | 3824 | -16% | -3% | 3801 | -27% | -14% | 3700 | -31% | -24% | 19% of 3824 | +24026% |
| soltracker | 8178 | 8159 | -19% | -51% | 8053 | -30% | -61% | 7673 | -36% | -65% | 16% of 8166 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 13006 | 12981 | -17% | -38% | 12853 | -29% | -56% | 12377 | -34% | -61% | 18% of 12992 | +7176% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3752 | 3746 | -12% | -28% | 3697 | -39% | -60% | 3557 | -41% | -65% | 23% of 3750 | +24730% |
| pass | 9254 | 9235 | -19% | -40% | 9156 | -25% | -55% | 8820 | -31% | -60% | 16% of 9242 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9433 | 9412 | -20% | -51% | 9300 | -31% | -61% | 8900 | -37% | -65% | 17% of 9420 | +103% |
| yes | 3573 | 3569 | -10% | -1% | 3553 | -22% | -6% | 3477 | -26% | -12% | 22% of 3572 | +25695% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9153 | 9131 | -18% | -48% | 9026 | -29% | -59% | 8651 | -35% | -63% | 18% of 9142 | +103% |
| yes | 3827 | 3824 | -16% | -3% | 3801 | -27% | -14% | 3700 | -31% | -24% | 19% of 3824 | +24026% |
