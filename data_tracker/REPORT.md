# Coin tracker

Updated 2026-12-21 22:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 15084 (each once, at first sight)
- Scam filter: 10593 pass, 4491 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4197 | 4189 | -17% | -4% | 4157 | -28% | -19% | 4089 | -32% | -32% | 20% of 4189 | +21977% |
| soltracker | 9909 | 9867 | -18% | -51% | 9740 | -30% | -60% | 9415 | -33% | -64% | 16% of 9874 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 15084 | 15030 | -17% | -40% | 14873 | -29% | -56% | 14487 | -32% | -61% | 18% of 15041 | +6216% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4491 | 4473 | -12% | -32% | 4423 | -37% | -60% | 4288 | -38% | -65% | 23% of 4477 | +20692% |
| pass | 10593 | 10557 | -19% | -41% | 10450 | -26% | -55% | 10199 | -30% | -60% | 16% of 10564 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 11274 | 11229 | -19% | -51% | 11091 | -31% | -61% | 10747 | -34% | -65% | 17% of 11237 | +104% |
| yes | 3810 | 3801 | -10% | -1% | 3782 | -22% | -7% | 3740 | -27% | -14% | 23% of 3804 | +24144% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 10861 | 10815 | -17% | -48% | 10690 | -30% | -59% | 10372 | -32% | -63% | 18% of 10826 | +104% |
| yes | 4197 | 4189 | -17% | -4% | 4157 | -28% | -19% | 4089 | -32% | -32% | 20% of 4189 | +21977% |
