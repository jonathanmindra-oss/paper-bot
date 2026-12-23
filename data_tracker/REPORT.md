# Coin tracker

Updated 2026-12-23 04:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 15931 (each once, at first sight)
- Scam filter: 11132 pass, 4799 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4379 | 4378 | -17% | -5% | 4339 | -28% | -23% | 4235 | -32% | -36% | 21% of 4378 | +21059% |
| soltracker | 10588 | 10560 | -18% | -51% | 10443 | -30% | -60% | 10041 | -33% | -64% | 16% of 10567 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 15931 | 15898 | -17% | -41% | 15743 | -29% | -57% | 15245 | -33% | -62% | 18% of 15909 | +5879% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4799 | 4787 | -13% | -36% | 4727 | -38% | -60% | 4546 | -39% | -65% | 23% of 4791 | +19370% |
| pass | 11132 | 11111 | -19% | -42% | 11016 | -26% | -55% | 10699 | -30% | -61% | 16% of 11118 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 11990 | 11961 | -19% | -51% | 11835 | -31% | -61% | 11413 | -35% | -65% | 17% of 11969 | +105% |
| yes | 3941 | 3937 | -10% | -1% | 3908 | -22% | -7% | 3832 | -26% | -15% | 23% of 3940 | +23369% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 11526 | 11494 | -17% | -48% | 11378 | -29% | -59% | 10984 | -33% | -63% | 17% of 11505 | +105% |
| yes | 4379 | 4378 | -17% | -5% | 4339 | -28% | -23% | 4235 | -32% | -36% | 21% of 4378 | +21059% |
