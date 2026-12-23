# Coin tracker

Updated 2026-12-23 17:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 16224 (each once, at first sight)
- Scam filter: 11322 pass, 4902 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4432 | 4429 | -17% | -5% | 4401 | -29% | -24% | 4287 | -32% | -37% | 20% of 4429 | +20764% |
| soltracker | 10829 | 10786 | -18% | -51% | 10684 | -31% | -60% | 10291 | -33% | -64% | 16% of 10793 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 16224 | 16174 | -17% | -41% | 16044 | -30% | -57% | 15543 | -33% | -62% | 18% of 16185 | +5770% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4902 | 4882 | -12% | -36% | 4829 | -38% | -60% | 4652 | -39% | -65% | 23% of 4886 | +18963% |
| pass | 11322 | 11292 | -19% | -43% | 11215 | -26% | -55% | 10891 | -30% | -61% | 16% of 11299 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 12251 | 12207 | -19% | -51% | 12095 | -32% | -61% | 11675 | -35% | -65% | 17% of 12215 | +105% |
| yes | 3973 | 3967 | -10% | -1% | 3949 | -23% | -8% | 3868 | -26% | -15% | 23% of 3970 | +23127% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 11766 | 11719 | -17% | -48% | 11617 | -30% | -59% | 11230 | -33% | -63% | 17% of 11730 | +104% |
| yes | 4432 | 4429 | -17% | -5% | 4401 | -29% | -24% | 4287 | -32% | -37% | 20% of 4429 | +20764% |
