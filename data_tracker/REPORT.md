# Coin tracker

Updated 2026-12-26 19:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 18147 (each once, at first sight)
- Scam filter: 12499 pass, 5648 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4800 | 4795 | -17% | -7% | 4773 | -30% | -31% | 4686 | -34% | -45% | 22% of 4795 | +19153% |
| soltracker | 12405 | 12372 | -19% | -51% | 12245 | -32% | -60% | 11907 | -35% | -64% | 16% of 12379 | +106% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 18147 | 18105 | -18% | -43% | 17958 | -31% | -57% | 17544 | -34% | -62% | 18% of 18116 | +5165% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5648 | 5632 | -13% | -39% | 5575 | -39% | -61% | 5437 | -41% | -65% | 23% of 5636 | +16439% |
| pass | 12499 | 12473 | -19% | -44% | 12383 | -27% | -56% | 12107 | -31% | -61% | 16% of 12480 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13919 | 13883 | -20% | -51% | 13751 | -33% | -61% | 13397 | -36% | -65% | 17% of 13891 | +103% |
| yes | 4228 | 4222 | -10% | -2% | 4207 | -23% | -9% | 4147 | -27% | -18% | 23% of 4225 | +21715% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13321 | 13284 | -18% | -49% | 13159 | -31% | -59% | 12832 | -34% | -63% | 17% of 13295 | +102% |
| yes | 4800 | 4795 | -17% | -7% | 4773 | -30% | -31% | 4686 | -34% | -45% | 22% of 4795 | +19153% |
