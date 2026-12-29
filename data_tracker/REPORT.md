# Coin tracker

Updated 2026-12-29 02:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 19536 (each once, at first sight)
- Scam filter: 13379 pass, 6157 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5088 | 5087 | -18% | -10% | 5052 | -31% | -36% | 4953 | -35% | -52% | 22% of 5087 | +18848% |
| soltracker | 13531 | 13500 | -19% | -51% | 13396 | -33% | -60% | 13009 | -36% | -64% | 16% of 13507 | +103% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 19536 | 19500 | -18% | -44% | 19364 | -32% | -58% | 18886 | -35% | -63% | 18% of 19511 | +4991% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6157 | 6145 | -14% | -40% | 6105 | -40% | -61% | 5918 | -42% | -65% | 23% of 6149 | +15020% |
| pass | 13379 | 13355 | -20% | -44% | 13259 | -28% | -56% | 12968 | -32% | -61% | 16% of 13362 | +372% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15125 | 15093 | -20% | -51% | 14980 | -34% | -61% | 14568 | -38% | -65% | 17% of 15101 | +100% |
| yes | 4411 | 4407 | -11% | -2% | 4384 | -24% | -10% | 4318 | -28% | -19% | 24% of 4410 | +21705% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14422 | 14387 | -18% | -49% | 14286 | -32% | -59% | 13907 | -35% | -63% | 17% of 14398 | +100% |
| yes | 5088 | 5087 | -18% | -10% | 5052 | -31% | -36% | 4953 | -35% | -52% | 22% of 5087 | +18848% |
