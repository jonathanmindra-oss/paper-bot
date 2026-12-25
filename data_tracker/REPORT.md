# Coin tracker

Updated 2026-12-25 04:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17191 (each once, at first sight)
- Scam filter: 11896 pass, 5295 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4624 | 4620 | -17% | -6% | 4594 | -30% | -28% | 4509 | -33% | -42% | 21% of 4620 | +19895% |
| soltracker | 11611 | 11585 | -18% | -51% | 11503 | -31% | -60% | 11124 | -34% | -64% | 16% of 11592 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17191 | 17157 | -17% | -42% | 17050 | -30% | -57% | 16589 | -33% | -62% | 18% of 17168 | +5436% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5295 | 5278 | -13% | -38% | 5237 | -39% | -61% | 5048 | -40% | -65% | 23% of 5282 | +17493% |
| pass | 11896 | 11879 | -19% | -44% | 11813 | -27% | -56% | 11541 | -30% | -61% | 16% of 11886 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13086 | 13059 | -19% | -51% | 12971 | -33% | -61% | 12565 | -35% | -65% | 17% of 13067 | +104% |
| yes | 4105 | 4098 | -11% | -2% | 4079 | -23% | -8% | 4024 | -26% | -17% | 23% of 4101 | +22393% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12541 | 12511 | -17% | -49% | 12430 | -31% | -59% | 12054 | -33% | -63% | 17% of 12522 | +104% |
| yes | 4624 | 4620 | -17% | -6% | 4594 | -30% | -28% | 4509 | -33% | -42% | 21% of 4620 | +19895% |
