# Coin tracker

Updated 2026-12-21 06:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 14669 (each once, at first sight)
- Scam filter: 10316 pass, 4353 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4120 | 4117 | -16% | -4% | 4098 | -28% | -18% | 4030 | -32% | -30% | 20% of 4117 | +22292% |
| soltracker | 9564 | 9546 | -18% | -51% | 9447 | -30% | -60% | 9064 | -34% | -64% | 16% of 9553 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 14669 | 14644 | -17% | -39% | 14528 | -29% | -56% | 14080 | -33% | -61% | 18% of 14655 | +6361% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4353 | 4346 | -11% | -31% | 4303 | -37% | -60% | 4141 | -38% | -65% | 23% of 4350 | +21266% |
| pass | 10316 | 10298 | -19% | -41% | 10225 | -26% | -55% | 9939 | -31% | -60% | 16% of 10305 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 10906 | 10886 | -19% | -51% | 10783 | -31% | -61% | 10378 | -36% | -65% | 17% of 10894 | +104% |
| yes | 3763 | 3758 | -10% | -1% | 3745 | -22% | -6% | 3702 | -27% | -14% | 23% of 3761 | +24382% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 10523 | 10501 | -17% | -48% | 10404 | -29% | -59% | 10024 | -34% | -63% | 18% of 10512 | +104% |
| yes | 4120 | 4117 | -16% | -4% | 4098 | -28% | -18% | 4030 | -32% | -30% | 20% of 4117 | +22292% |
