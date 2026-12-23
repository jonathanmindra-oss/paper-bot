# Coin tracker

Updated 2026-12-23 21:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 16363 (each once, at first sight)
- Scam filter: 11397 pass, 4966 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4459 | 4450 | -17% | -5% | 4423 | -29% | -24% | 4320 | -32% | -38% | 21% of 4450 | +20661% |
| soltracker | 10942 | 10916 | -18% | -51% | 10765 | -31% | -60% | 10405 | -33% | -64% | 16% of 10923 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 16363 | 16324 | -17% | -41% | 16147 | -30% | -57% | 15688 | -33% | -62% | 18% of 16335 | +5734% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4966 | 4949 | -12% | -36% | 4865 | -38% | -60% | 4705 | -39% | -65% | 23% of 4953 | +18823% |
| pass | 11397 | 11375 | -18% | -43% | 11282 | -26% | -55% | 10983 | -30% | -61% | 16% of 11382 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 12369 | 12339 | -19% | -51% | 12183 | -32% | -61% | 11794 | -35% | -65% | 17% of 12347 | +105% |
| yes | 3994 | 3985 | -10% | -1% | 3964 | -23% | -8% | 3894 | -26% | -16% | 23% of 3988 | +23040% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 11878 | 11848 | -17% | -48% | 11698 | -30% | -59% | 11342 | -33% | -63% | 17% of 11859 | +104% |
| yes | 4459 | 4450 | -17% | -5% | 4423 | -29% | -24% | 4320 | -32% | -38% | 21% of 4450 | +20661% |
