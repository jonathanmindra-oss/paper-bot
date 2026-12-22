# Coin tracker

Updated 2026-12-22 15:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 15494 (each once, at first sight)
- Scam filter: 10859 pass, 4635 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4278 | 4273 | -17% | -5% | 4255 | -28% | -21% | 4149 | -32% | -33% | 20% of 4273 | +21473% |
| soltracker | 10247 | 10209 | -18% | -51% | 10123 | -31% | -60% | 9715 | -33% | -64% | 15% of 10216 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 15494 | 15447 | -17% | -40% | 15345 | -29% | -56% | 14841 | -32% | -62% | 18% of 15458 | +6028% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4635 | 4616 | -12% | -33% | 4583 | -37% | -60% | 4413 | -38% | -65% | 23% of 4620 | +19975% |
| pass | 10859 | 10831 | -19% | -42% | 10762 | -26% | -55% | 10428 | -30% | -60% | 16% of 10838 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 11629 | 11588 | -19% | -51% | 11498 | -32% | -61% | 11064 | -34% | -65% | 17% of 11596 | +104% |
| yes | 3865 | 3859 | -10% | -1% | 3847 | -22% | -7% | 3777 | -26% | -14% | 23% of 3862 | +23738% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 11190 | 11148 | -17% | -48% | 11064 | -30% | -59% | 10666 | -32% | -63% | 17% of 11159 | +104% |
| yes | 4278 | 4273 | -17% | -5% | 4255 | -28% | -21% | 4149 | -32% | -33% | 20% of 4273 | +21473% |
