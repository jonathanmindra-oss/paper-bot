# Coin tracker

Updated 2026-12-28 11:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 19087 (each once, at first sight)
- Scam filter: 13093 pass, 5994 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4990 | 4988 | -18% | -9% | 4972 | -30% | -34% | 4880 | -35% | -50% | 22% of 4988 | +18389% |
| soltracker | 13170 | 13144 | -19% | -51% | 13054 | -33% | -60% | 12687 | -36% | -64% | 16% of 13151 | +103% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 19087 | 19055 | -18% | -44% | 18949 | -32% | -58% | 18498 | -35% | -63% | 18% of 19066 | +4898% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5994 | 5984 | -14% | -40% | 5939 | -40% | -61% | 5761 | -42% | -65% | 23% of 5988 | +15436% |
| pass | 13093 | 13071 | -20% | -44% | 13010 | -28% | -56% | 12737 | -32% | -61% | 16% of 13078 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 14737 | 14709 | -20% | -51% | 14614 | -34% | -61% | 14228 | -37% | -65% | 17% of 14717 | +100% |
| yes | 4350 | 4346 | -11% | -2% | 4335 | -23% | -10% | 4270 | -28% | -19% | 24% of 4349 | +21077% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14071 | 14041 | -18% | -49% | 13951 | -32% | -59% | 13592 | -35% | -63% | 17% of 14052 | +100% |
| yes | 4990 | 4988 | -18% | -9% | 4972 | -30% | -34% | 4880 | -35% | -50% | 22% of 4988 | +18389% |
