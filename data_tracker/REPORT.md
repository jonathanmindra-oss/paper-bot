# Coin tracker

Updated 2026-12-30 01:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20138 (each once, at first sight)
- Scam filter: 13751 pass, 6387 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5216 | 5207 | -18% | -10% | 5170 | -31% | -37% | 5086 | -35% | -56% | 23% of 5207 | +18420% |
| soltracker | 14009 | 13987 | -19% | -51% | 13858 | -33% | -60% | 13503 | -37% | -64% | 16% of 13994 | +102% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20138 | 20103 | -18% | -44% | 19938 | -32% | -58% | 19502 | -36% | -63% | 18% of 20114 | +4849% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6387 | 6378 | -14% | -40% | 6319 | -40% | -61% | 6146 | -43% | -65% | 23% of 6382 | +14514% |
| pass | 13751 | 13725 | -20% | -44% | 13619 | -28% | -56% | 13356 | -32% | -61% | 16% of 13732 | +364% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15631 | 15604 | -20% | -51% | 15466 | -35% | -61% | 15096 | -38% | -65% | 17% of 15612 | +99% |
| yes | 4507 | 4499 | -11% | -2% | 4472 | -24% | -11% | 4406 | -28% | -20% | 24% of 4502 | +21280% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14896 | 14870 | -18% | -49% | 14742 | -33% | -59% | 14390 | -36% | -63% | 17% of 14881 | +100% |
| yes | 5216 | 5207 | -18% | -10% | 5170 | -31% | -37% | 5086 | -35% | -56% | 23% of 5207 | +18420% |
