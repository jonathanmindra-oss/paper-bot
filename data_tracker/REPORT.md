# Coin tracker

Updated 2026-12-27 03:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 18363 (each once, at first sight)
- Scam filter: 12653 pass, 5710 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4856 | 4850 | -18% | -8% | 4814 | -30% | -32% | 4740 | -34% | -47% | 22% of 4850 | +18990% |
| soltracker | 12568 | 12544 | -19% | -51% | 12448 | -33% | -60% | 12064 | -35% | -64% | 16% of 12551 | +105% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 18363 | 18329 | -18% | -43% | 18198 | -31% | -57% | 17749 | -34% | -62% | 18% of 18340 | +5098% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5710 | 5699 | -14% | -39% | 5664 | -39% | -61% | 5502 | -41% | -65% | 23% of 5703 | +16182% |
| pass | 12653 | 12630 | -20% | -44% | 12534 | -28% | -56% | 12247 | -31% | -61% | 16% of 12637 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 14105 | 14076 | -20% | -51% | 13967 | -34% | -61% | 13565 | -37% | -65% | 17% of 14084 | +102% |
| yes | 4258 | 4253 | -11% | -2% | 4231 | -23% | -9% | 4184 | -27% | -19% | 24% of 4256 | +21592% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13481 | 13453 | -18% | -49% | 13358 | -32% | -59% | 12983 | -35% | -63% | 17% of 13464 | +102% |
| yes | 4856 | 4850 | -18% | -8% | 4814 | -30% | -32% | 4740 | -34% | -47% | 22% of 4850 | +18990% |
