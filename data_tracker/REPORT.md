# Coin tracker

Updated 2027-01-01 05:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 21279 (each once, at first sight)
- Scam filter: 14519 pass, 6760 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5501 | 5494 | -19% | -13% | 5470 | -32% | -44% | 5368 | -36% | -61% | 24% of 5494 | +17414% |
| soltracker | 14879 | 14870 | -19% | -50% | 14800 | -33% | -59% | 14501 | -37% | -64% | 15% of 14877 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 21279 | 21259 | -18% | -44% | 21167 | -32% | -58% | 20770 | -36% | -63% | 19% of 21270 | +4572% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6760 | 6755 | -15% | -40% | 6717 | -40% | -60% | 6589 | -43% | -65% | 23% of 6759 | +13659% |
| pass | 14519 | 14504 | -20% | -44% | 14450 | -29% | -56% | 14181 | -33% | -62% | 17% of 14511 | +348% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16568 | 16557 | -20% | -51% | 16480 | -34% | -60% | 16157 | -38% | -65% | 17% of 16565 | +98% |
| yes | 4711 | 4702 | -12% | -2% | 4687 | -25% | -13% | 4613 | -28% | -23% | 25% of 4705 | +20307% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15752 | 15739 | -18% | -48% | 15671 | -32% | -58% | 15376 | -36% | -63% | 17% of 15750 | +98% |
| yes | 5501 | 5494 | -19% | -13% | 5470 | -32% | -44% | 5368 | -36% | -61% | 24% of 5494 | +17414% |
