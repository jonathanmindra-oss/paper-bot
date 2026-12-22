# Coin tracker

Updated 2026-12-22 16:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 15528 (each once, at first sight)
- Scam filter: 10883 pass, 4645 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4283 | 4277 | -17% | -5% | 4256 | -28% | -21% | 4155 | -32% | -33% | 20% of 4277 | +21468% |
| soltracker | 10276 | 10240 | -18% | -51% | 10142 | -31% | -60% | 9741 | -33% | -64% | 15% of 10247 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 15528 | 15482 | -17% | -40% | 15365 | -29% | -56% | 14872 | -32% | -62% | 18% of 15493 | +6021% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4645 | 4631 | -12% | -34% | 4589 | -37% | -60% | 4424 | -38% | -65% | 23% of 4635 | +19949% |
| pass | 10883 | 10851 | -19% | -42% | 10776 | -26% | -55% | 10448 | -30% | -60% | 16% of 10858 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 11659 | 11621 | -19% | -51% | 11518 | -32% | -61% | 11091 | -34% | -65% | 17% of 11629 | +104% |
| yes | 3869 | 3861 | -10% | -1% | 3847 | -22% | -7% | 3781 | -26% | -15% | 23% of 3864 | +23738% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 11219 | 11179 | -17% | -48% | 11083 | -30% | -59% | 10691 | -32% | -63% | 17% of 11190 | +104% |
| yes | 4283 | 4277 | -17% | -5% | 4256 | -28% | -21% | 4155 | -32% | -33% | 20% of 4277 | +21468% |
