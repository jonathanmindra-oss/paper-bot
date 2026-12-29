# Coin tracker

Updated 2026-12-29 17:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 19892 (each once, at first sight)
- Scam filter: 13593 pass, 6299 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5160 | 5151 | -18% | -10% | 5127 | -31% | -37% | 5031 | -35% | -53% | 22% of 5151 | +18573% |
| soltracker | 13817 | 13801 | -19% | -51% | 13675 | -33% | -60% | 13326 | -36% | -64% | 16% of 13808 | +103% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 19892 | 19863 | -18% | -43% | 19715 | -32% | -58% | 19276 | -35% | -63% | 18% of 19874 | +4903% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6299 | 6289 | -14% | -40% | 6224 | -40% | -61% | 6075 | -43% | -65% | 23% of 6293 | +14734% |
| pass | 13593 | 13574 | -20% | -44% | 13491 | -28% | -56% | 13201 | -32% | -61% | 16% of 13581 | +367% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15426 | 15406 | -20% | -51% | 15276 | -34% | -61% | 14906 | -38% | -65% | 17% of 15414 | +100% |
| yes | 4466 | 4457 | -11% | -2% | 4439 | -24% | -11% | 4370 | -27% | -20% | 24% of 4460 | +21437% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14706 | 14686 | -18% | -49% | 14562 | -32% | -59% | 14219 | -36% | -63% | 17% of 14697 | +100% |
| yes | 5160 | 5151 | -18% | -10% | 5127 | -31% | -37% | 5031 | -35% | -53% | 22% of 5151 | +18573% |
