# Coin tracker

Updated 2026-12-25 06:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17232 (each once, at first sight)
- Scam filter: 11917 pass, 5315 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4631 | 4627 | -17% | -6% | 4607 | -30% | -28% | 4516 | -33% | -42% | 21% of 4627 | +19839% |
| soltracker | 11645 | 11623 | -18% | -51% | 11528 | -32% | -60% | 11168 | -34% | -64% | 16% of 11630 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17232 | 17202 | -17% | -43% | 17087 | -30% | -57% | 16640 | -33% | -62% | 18% of 17213 | +5424% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5315 | 5304 | -13% | -38% | 5250 | -39% | -61% | 5070 | -40% | -65% | 23% of 5308 | +17451% |
| pass | 11917 | 11898 | -19% | -44% | 11837 | -27% | -56% | 11570 | -30% | -61% | 16% of 11905 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13119 | 13097 | -19% | -51% | 13000 | -33% | -61% | 12611 | -35% | -65% | 17% of 13105 | +104% |
| yes | 4113 | 4105 | -10% | -2% | 4087 | -23% | -8% | 4029 | -26% | -17% | 23% of 4108 | +22350% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12575 | 12549 | -17% | -49% | 12454 | -31% | -59% | 12098 | -33% | -63% | 17% of 12560 | +104% |
| yes | 4631 | 4627 | -17% | -6% | 4607 | -30% | -28% | 4516 | -33% | -42% | 21% of 4627 | +19839% |
