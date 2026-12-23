# Coin tracker

Updated 2026-12-23 14:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 16151 (each once, at first sight)
- Scam filter: 11283 pass, 4868 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4418 | 4410 | -17% | -5% | 4391 | -29% | -24% | 4273 | -32% | -36% | 21% of 4410 | +20811% |
| soltracker | 10770 | 10738 | -18% | -51% | 10648 | -30% | -60% | 10225 | -33% | -64% | 16% of 10745 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 16151 | 16107 | -17% | -41% | 15998 | -29% | -57% | 15463 | -33% | -62% | 18% of 16118 | +5787% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4868 | 4852 | -12% | -36% | 4813 | -38% | -60% | 4622 | -39% | -65% | 23% of 4856 | +19025% |
| pass | 11283 | 11255 | -19% | -42% | 11185 | -26% | -55% | 10841 | -30% | -61% | 16% of 11262 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 12187 | 12153 | -19% | -51% | 12054 | -32% | -61% | 11604 | -35% | -65% | 17% of 12161 | +105% |
| yes | 3964 | 3954 | -10% | -1% | 3944 | -23% | -8% | 3859 | -26% | -15% | 23% of 3957 | +23157% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 11707 | 11671 | -17% | -48% | 11581 | -30% | -59% | 11164 | -33% | -63% | 17% of 11682 | +105% |
| yes | 4418 | 4410 | -17% | -5% | 4391 | -29% | -24% | 4273 | -32% | -36% | 21% of 4410 | +20811% |
