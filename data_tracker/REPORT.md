# Coin tracker

Updated 2026-12-27 08:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 18446 (each once, at first sight)
- Scam filter: 12704 pass, 5742 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4874 | 4873 | -18% | -8% | 4845 | -30% | -32% | 4758 | -34% | -47% | 22% of 4873 | +18869% |
| soltracker | 12636 | 12615 | -19% | -51% | 12538 | -33% | -60% | 12142 | -35% | -64% | 16% of 12622 | +105% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 18446 | 18420 | -18% | -43% | 18318 | -31% | -57% | 17844 | -35% | -62% | 18% of 18431 | +5065% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5742 | 5729 | -14% | -39% | 5695 | -39% | -61% | 5539 | -41% | -65% | 23% of 5733 | +16095% |
| pass | 12704 | 12691 | -20% | -44% | 12623 | -28% | -56% | 12305 | -32% | -61% | 16% of 12698 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 14178 | 14156 | -20% | -51% | 14068 | -34% | -61% | 13646 | -37% | -65% | 17% of 14164 | +102% |
| yes | 4268 | 4264 | -11% | -2% | 4250 | -23% | -10% | 4198 | -27% | -19% | 24% of 4267 | +21496% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13546 | 13521 | -18% | -49% | 13447 | -32% | -59% | 13060 | -35% | -63% | 17% of 13532 | +102% |
| yes | 4874 | 4873 | -18% | -8% | 4845 | -30% | -32% | 4758 | -34% | -47% | 22% of 4873 | +18869% |
