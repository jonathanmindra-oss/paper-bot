# Coin tracker

Updated 2026-12-23 20:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 16336 (each once, at first sight)
- Scam filter: 11382 pass, 4954 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4451 | 4446 | -17% | -5% | 4413 | -29% | -24% | 4311 | -32% | -38% | 21% of 4446 | +20708% |
| soltracker | 10923 | 10883 | -17% | -51% | 10752 | -31% | -60% | 10385 | -33% | -64% | 16% of 10890 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 16336 | 16287 | -17% | -41% | 16124 | -30% | -57% | 15659 | -33% | -62% | 18% of 16298 | +5742% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4954 | 4929 | -12% | -36% | 4858 | -38% | -60% | 4693 | -39% | -65% | 23% of 4933 | +18850% |
| pass | 11382 | 11358 | -18% | -43% | 11266 | -26% | -55% | 10966 | -30% | -61% | 16% of 11365 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 12347 | 12306 | -19% | -51% | 12167 | -32% | -61% | 11773 | -35% | -65% | 17% of 12314 | +105% |
| yes | 3989 | 3981 | -10% | -1% | 3957 | -23% | -8% | 3886 | -26% | -16% | 23% of 3984 | +23081% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 11859 | 11815 | -16% | -48% | 11685 | -30% | -59% | 11322 | -33% | -63% | 17% of 11826 | +104% |
| yes | 4451 | 4446 | -17% | -5% | 4413 | -29% | -24% | 4311 | -32% | -38% | 21% of 4446 | +20708% |
