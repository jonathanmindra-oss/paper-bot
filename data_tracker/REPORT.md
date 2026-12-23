# Coin tracker

Updated 2026-12-23 19:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 16299 (each once, at first sight)
- Scam filter: 11366 pass, 4933 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4447 | 4440 | -17% | -5% | 4409 | -29% | -24% | 4300 | -32% | -37% | 21% of 4440 | +20726% |
| soltracker | 10890 | 10859 | -17% | -51% | 10728 | -31% | -60% | 10369 | -33% | -64% | 16% of 10866 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 16299 | 16258 | -17% | -41% | 16096 | -30% | -57% | 15633 | -33% | -62% | 18% of 16269 | +5752% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4933 | 4918 | -12% | -36% | 4846 | -38% | -60% | 4684 | -39% | -65% | 23% of 4922 | +18897% |
| pass | 11366 | 11340 | -18% | -43% | 11250 | -26% | -55% | 10949 | -30% | -61% | 16% of 11347 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 12314 | 12281 | -19% | -51% | 12143 | -32% | -61% | 11756 | -35% | -65% | 17% of 12289 | +105% |
| yes | 3985 | 3977 | -10% | -1% | 3953 | -23% | -8% | 3877 | -26% | -16% | 23% of 3980 | +23104% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 11826 | 11792 | -16% | -48% | 11661 | -30% | -59% | 11307 | -33% | -63% | 17% of 11803 | +104% |
| yes | 4447 | 4440 | -17% | -5% | 4409 | -29% | -24% | 4300 | -32% | -37% | 21% of 4440 | +20726% |
