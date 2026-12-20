# Coin tracker

Updated 2026-12-20 21:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 14453 (each once, at first sight)
- Scam filter: 10179 pass, 4274 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4079 | 4075 | -16% | -4% | 4051 | -28% | -17% | 3984 | -32% | -29% | 20% of 4075 | +22549% |
| soltracker | 9387 | 9354 | -18% | -51% | 9224 | -30% | -60% | 8880 | -34% | -64% | 16% of 9361 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 14453 | 14412 | -17% | -39% | 14261 | -29% | -56% | 13853 | -33% | -61% | 18% of 14423 | +6478% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4274 | 4257 | -12% | -31% | 4208 | -37% | -60% | 4063 | -38% | -65% | 23% of 4261 | +21743% |
| pass | 10179 | 10155 | -19% | -41% | 10053 | -26% | -55% | 9790 | -31% | -60% | 16% of 10162 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 10719 | 10684 | -20% | -51% | 10543 | -32% | -61% | 10182 | -35% | -65% | 17% of 10692 | +103% |
| yes | 3734 | 3728 | -10% | -1% | 3718 | -22% | -6% | 3671 | -26% | -14% | 22% of 3731 | +24559% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 10348 | 10311 | -17% | -48% | 10184 | -30% | -59% | 9843 | -34% | -63% | 18% of 10322 | +104% |
| yes | 4079 | 4075 | -16% | -4% | 4051 | -28% | -17% | 3984 | -32% | -29% | 20% of 4075 | +22549% |
