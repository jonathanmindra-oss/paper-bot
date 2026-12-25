# Coin tracker

Updated 2026-12-25 04:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17204 (each once, at first sight)
- Scam filter: 11901 pass, 5303 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4626 | 4622 | -17% | -6% | 4596 | -30% | -28% | 4511 | -33% | -42% | 21% of 4622 | +19887% |
| soltracker | 11622 | 11598 | -18% | -51% | 11503 | -31% | -60% | 11135 | -34% | -64% | 16% of 11605 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17204 | 17172 | -17% | -43% | 17052 | -30% | -57% | 16602 | -33% | -62% | 18% of 17183 | +5435% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5303 | 5289 | -13% | -38% | 5238 | -39% | -61% | 5055 | -40% | -65% | 23% of 5293 | +17490% |
| pass | 11901 | 11883 | -19% | -44% | 11814 | -27% | -56% | 11547 | -30% | -61% | 16% of 11890 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13097 | 13072 | -19% | -51% | 12971 | -33% | -61% | 12576 | -35% | -65% | 17% of 13080 | +104% |
| yes | 4107 | 4100 | -10% | -2% | 4081 | -23% | -8% | 4026 | -26% | -17% | 23% of 4103 | +22383% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12552 | 12524 | -17% | -49% | 12430 | -31% | -59% | 12065 | -33% | -63% | 17% of 12535 | +104% |
| yes | 4626 | 4622 | -17% | -6% | 4596 | -30% | -28% | 4511 | -33% | -42% | 21% of 4622 | +19887% |
