# Coin tracker

Updated 2026-12-24 20:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17004 (each once, at first sight)
- Scam filter: 11779 pass, 5225 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4582 | 4578 | -17% | -6% | 4549 | -29% | -26% | 4450 | -32% | -41% | 21% of 4578 | +20092% |
| soltracker | 11465 | 11422 | -18% | -51% | 11293 | -31% | -60% | 10919 | -34% | -64% | 16% of 11429 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17004 | 16953 | -17% | -42% | 16795 | -30% | -57% | 16327 | -33% | -62% | 18% of 16964 | +5517% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5225 | 5199 | -13% | -38% | 5133 | -38% | -60% | 4950 | -40% | -65% | 23% of 5203 | +17846% |
| pass | 11779 | 11754 | -19% | -43% | 11662 | -26% | -56% | 11377 | -30% | -61% | 16% of 11761 | +89% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 12929 | 12882 | -19% | -51% | 12743 | -32% | -61% | 12342 | -35% | -65% | 17% of 12890 | +105% |
| yes | 4075 | 4071 | -10% | -2% | 4052 | -23% | -8% | 3985 | -26% | -17% | 23% of 4074 | +22542% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12396 | 12349 | -17% | -49% | 12220 | -30% | -59% | 11851 | -33% | -63% | 17% of 12360 | +104% |
| yes | 4582 | 4578 | -17% | -6% | 4549 | -29% | -26% | 4450 | -32% | -41% | 21% of 4578 | +20092% |
