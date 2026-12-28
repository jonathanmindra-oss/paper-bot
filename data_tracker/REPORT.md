# Coin tracker

Updated 2026-12-28 01:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 18873 (each once, at first sight)
- Scam filter: 12960 pass, 5913 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4951 | 4949 | -18% | -9% | 4921 | -30% | -33% | 4842 | -35% | -49% | 22% of 4949 | +18578% |
| soltracker | 12993 | 12979 | -19% | -51% | 12849 | -33% | -60% | 12526 | -36% | -64% | 16% of 12986 | +104% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 18873 | 18853 | -18% | -44% | 18697 | -31% | -58% | 18303 | -35% | -63% | 18% of 18864 | +4963% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5913 | 5906 | -14% | -40% | 5841 | -40% | -61% | 5693 | -42% | -65% | 23% of 5910 | +15694% |
| pass | 12960 | 12947 | -20% | -44% | 12856 | -28% | -56% | 12610 | -32% | -61% | 16% of 12954 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 14553 | 14538 | -20% | -51% | 14404 | -34% | -61% | 14055 | -37% | -65% | 17% of 14546 | +101% |
| yes | 4320 | 4315 | -10% | -2% | 4293 | -23% | -10% | 4248 | -28% | -19% | 24% of 4318 | +21282% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13896 | 13878 | -18% | -49% | 13750 | -32% | -59% | 13435 | -35% | -63% | 17% of 13889 | +101% |
| yes | 4951 | 4949 | -18% | -9% | 4921 | -30% | -33% | 4842 | -35% | -49% | 22% of 4949 | +18578% |
