# Coin tracker

Updated 2026-12-28 21:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 19408 (each once, at first sight)
- Scam filter: 13290 pass, 6118 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5063 | 5056 | -18% | -9% | 5007 | -31% | -34% | 4932 | -35% | -51% | 22% of 5056 | +19017% |
| soltracker | 13426 | 13394 | -19% | -51% | 13258 | -33% | -60% | 12907 | -36% | -64% | 16% of 13401 | +103% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 19408 | 19366 | -18% | -43% | 19187 | -32% | -58% | 18766 | -35% | -63% | 18% of 19377 | +5036% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6118 | 6105 | -14% | -40% | 6034 | -40% | -61% | 5870 | -42% | -65% | 23% of 6109 | +15195% |
| pass | 13290 | 13261 | -20% | -44% | 13153 | -28% | -56% | 12896 | -32% | -61% | 16% of 13268 | +374% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15016 | 14980 | -20% | -51% | 14830 | -34% | -61% | 14464 | -37% | -65% | 17% of 14988 | +100% |
| yes | 4392 | 4386 | -11% | -2% | 4357 | -23% | -10% | 4302 | -28% | -19% | 24% of 4389 | +21839% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14319 | 14284 | -18% | -49% | 14154 | -32% | -59% | 13808 | -35% | -63% | 17% of 14295 | +100% |
| yes | 5063 | 5056 | -18% | -9% | 5007 | -31% | -34% | 4932 | -35% | -51% | 22% of 5056 | +19017% |
