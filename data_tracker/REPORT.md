# Coin tracker

Updated 2026-12-25 05:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17222 (each once, at first sight)
- Scam filter: 11911 pass, 5311 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4630 | 4627 | -17% | -6% | 4606 | -30% | -28% | 4516 | -33% | -42% | 21% of 4627 | +19844% |
| soltracker | 11636 | 11615 | -18% | -51% | 11528 | -32% | -60% | 11168 | -34% | -64% | 16% of 11622 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17222 | 17194 | -17% | -42% | 17086 | -30% | -57% | 16640 | -33% | -62% | 18% of 17205 | +5424% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5311 | 5299 | -13% | -38% | 5250 | -39% | -61% | 5070 | -40% | -65% | 23% of 5303 | +17451% |
| pass | 11911 | 11895 | -19% | -44% | 11836 | -27% | -56% | 11570 | -30% | -61% | 16% of 11902 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13110 | 13089 | -19% | -51% | 13000 | -33% | -61% | 12611 | -35% | -65% | 17% of 13097 | +104% |
| yes | 4112 | 4105 | -10% | -2% | 4086 | -23% | -8% | 4029 | -26% | -17% | 23% of 4108 | +22355% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12566 | 12541 | -17% | -49% | 12454 | -31% | -59% | 12098 | -33% | -63% | 17% of 12552 | +104% |
| yes | 4630 | 4627 | -17% | -6% | 4606 | -30% | -28% | 4516 | -33% | -42% | 21% of 4627 | +19844% |
