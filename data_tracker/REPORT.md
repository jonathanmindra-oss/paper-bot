# Coin tracker

Updated 2026-12-19 14:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 13663 (each once, at first sight)
- Scam filter: 9673 pass, 3990 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3945 | 3943 | -15% | -3% | 3933 | -27% | -15% | 3847 | -32% | -27% | 19% of 3943 | +23224% |
| soltracker | 8724 | 8699 | -19% | -51% | 8633 | -31% | -60% | 8293 | -37% | -64% | 16% of 8706 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 13663 | 13632 | -17% | -38% | 13557 | -29% | -56% | 13136 | -35% | -61% | 18% of 13643 | +6809% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3990 | 3975 | -12% | -30% | 3947 | -39% | -60% | 3795 | -42% | -65% | 23% of 3979 | +23170% |
| pass | 9673 | 9657 | -19% | -40% | 9610 | -25% | -55% | 9341 | -32% | -60% | 16% of 9664 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 10012 | 9986 | -20% | -51% | 9918 | -32% | -61% | 9555 | -38% | -65% | 17% of 9994 | +103% |
| yes | 3651 | 3646 | -9% | -1% | 3639 | -22% | -6% | 3581 | -26% | -13% | 22% of 3649 | +25090% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9692 | 9663 | -18% | -48% | 9598 | -30% | -59% | 9263 | -36% | -63% | 18% of 9674 | +103% |
| yes | 3945 | 3943 | -15% | -3% | 3933 | -27% | -15% | 3847 | -32% | -27% | 19% of 3943 | +23224% |
