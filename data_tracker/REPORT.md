# Coin tracker

Updated 2026-12-27 12:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 18530 (each once, at first sight)
- Scam filter: 12754 pass, 5776 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4882 | 4880 | -18% | -8% | 4871 | -30% | -33% | 4769 | -34% | -48% | 22% of 4880 | +18768% |
| soltracker | 12713 | 12684 | -19% | -51% | 12617 | -32% | -60% | 12220 | -35% | -64% | 16% of 12691 | +105% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 18530 | 18495 | -18% | -43% | 18420 | -31% | -57% | 17931 | -35% | -62% | 18% of 18506 | +5037% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5776 | 5760 | -14% | -39% | 5729 | -40% | -61% | 5565 | -41% | -65% | 23% of 5764 | +15999% |
| pass | 12754 | 12735 | -20% | -44% | 12691 | -28% | -56% | 12366 | -32% | -61% | 16% of 12742 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 14255 | 14225 | -20% | -51% | 14157 | -34% | -61% | 13726 | -37% | -65% | 17% of 14233 | +102% |
| yes | 4275 | 4270 | -11% | -2% | 4263 | -23% | -10% | 4205 | -27% | -19% | 24% of 4273 | +21431% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13622 | 13589 | -18% | -49% | 13523 | -32% | -59% | 13136 | -35% | -63% | 17% of 13600 | +102% |
| yes | 4882 | 4880 | -18% | -8% | 4871 | -30% | -33% | 4769 | -34% | -48% | 22% of 4880 | +18768% |
