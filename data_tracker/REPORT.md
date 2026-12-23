# Coin tracker

Updated 2026-12-23 08:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 15993 (each once, at first sight)
- Scam filter: 11180 pass, 4813 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4389 | 4385 | -17% | -5% | 4369 | -29% | -24% | 4254 | -32% | -36% | 21% of 4385 | +20915% |
| soltracker | 10641 | 10615 | -18% | -51% | 10520 | -30% | -60% | 10101 | -34% | -64% | 16% of 10622 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 15993 | 15959 | -17% | -41% | 15849 | -29% | -57% | 15323 | -33% | -62% | 18% of 15970 | +5840% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4813 | 4800 | -13% | -36% | 4770 | -38% | -60% | 4574 | -39% | -65% | 23% of 4804 | +19196% |
| pass | 11180 | 11159 | -19% | -42% | 11079 | -26% | -55% | 10749 | -30% | -61% | 16% of 11166 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 12048 | 12019 | -19% | -51% | 11917 | -32% | -61% | 11476 | -35% | -65% | 17% of 12027 | +105% |
| yes | 3945 | 3940 | -10% | -1% | 3932 | -22% | -8% | 3847 | -26% | -15% | 23% of 3943 | +23227% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 11578 | 11548 | -17% | -48% | 11454 | -30% | -59% | 11043 | -33% | -63% | 17% of 11559 | +105% |
| yes | 4389 | 4385 | -17% | -5% | 4369 | -29% | -24% | 4254 | -32% | -36% | 21% of 4385 | +20915% |
