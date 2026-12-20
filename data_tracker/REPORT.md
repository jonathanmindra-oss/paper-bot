# Coin tracker

Updated 2026-12-20 15:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 14284 (each once, at first sight)
- Scam filter: 10070 pass, 4214 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4053 | 4049 | -16% | -4% | 4037 | -28% | -17% | 3950 | -32% | -29% | 20% of 4049 | +22627% |
| soltracker | 9241 | 9205 | -19% | -51% | 9117 | -30% | -60% | 8747 | -35% | -64% | 16% of 9212 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 14284 | 14240 | -17% | -39% | 14140 | -29% | -56% | 13687 | -34% | -61% | 18% of 14251 | +6533% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4214 | 4202 | -12% | -31% | 4164 | -36% | -60% | 4001 | -41% | -65% | 23% of 4206 | +21972% |
| pass | 10070 | 10038 | -19% | -40% | 9976 | -26% | -55% | 9686 | -31% | -60% | 16% of 10045 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 10562 | 10523 | -20% | -51% | 10432 | -31% | -61% | 10036 | -36% | -65% | 17% of 10531 | +104% |
| yes | 3722 | 3717 | -10% | -1% | 3708 | -22% | -6% | 3651 | -26% | -14% | 22% of 3720 | +24625% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 10205 | 10165 | -17% | -48% | 10077 | -29% | -59% | 9711 | -35% | -63% | 18% of 10176 | +104% |
| yes | 4053 | 4049 | -16% | -4% | 4037 | -28% | -17% | 3950 | -32% | -29% | 20% of 4049 | +22627% |
