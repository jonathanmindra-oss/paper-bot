# Coin tracker

Updated 2026-12-23 12:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 16080 (each once, at first sight)
- Scam filter: 11236 pass, 4844 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4404 | 4400 | -17% | -5% | 4382 | -29% | -24% | 4264 | -32% | -36% | 21% of 4400 | +20853% |
| soltracker | 10713 | 10682 | -18% | -51% | 10599 | -30% | -60% | 10173 | -33% | -64% | 16% of 10689 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 16080 | 16041 | -17% | -41% | 15940 | -29% | -57% | 15403 | -33% | -62% | 18% of 16052 | +5807% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4844 | 4829 | -13% | -36% | 4798 | -38% | -60% | 4597 | -39% | -65% | 23% of 4833 | +19085% |
| pass | 11236 | 11212 | -19% | -43% | 11142 | -26% | -55% | 10806 | -30% | -61% | 16% of 11219 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 12126 | 12092 | -19% | -51% | 12001 | -32% | -61% | 11550 | -35% | -65% | 17% of 12100 | +105% |
| yes | 3954 | 3949 | -10% | -1% | 3939 | -23% | -8% | 3853 | -26% | -15% | 23% of 3952 | +23186% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 11650 | 11615 | -17% | -48% | 11532 | -30% | -59% | 11113 | -33% | -63% | 17% of 11626 | +105% |
| yes | 4404 | 4400 | -17% | -5% | 4382 | -29% | -24% | 4264 | -32% | -36% | 21% of 4400 | +20853% |
