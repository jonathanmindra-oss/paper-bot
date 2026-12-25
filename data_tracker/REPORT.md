# Coin tracker

Updated 2026-12-25 05:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17215 (each once, at first sight)
- Scam filter: 11906 pass, 5309 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4629 | 4626 | -17% | -6% | 4603 | -30% | -28% | 4514 | -33% | -42% | 21% of 4626 | +19857% |
| soltracker | 11630 | 11604 | -18% | -51% | 11522 | -31% | -60% | 11156 | -34% | -64% | 16% of 11611 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17215 | 17182 | -17% | -42% | 17077 | -30% | -57% | 16626 | -33% | -62% | 18% of 17193 | +5427% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5309 | 5292 | -13% | -38% | 5247 | -39% | -61% | 5064 | -40% | -65% | 23% of 5296 | +17461% |
| pass | 11906 | 11890 | -19% | -44% | 11830 | -27% | -56% | 11562 | -30% | -61% | 16% of 11897 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13105 | 13078 | -19% | -51% | 12993 | -33% | -61% | 12598 | -35% | -65% | 17% of 13086 | +104% |
| yes | 4110 | 4104 | -10% | -2% | 4084 | -23% | -8% | 4028 | -26% | -17% | 23% of 4107 | +22366% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12560 | 12530 | -17% | -49% | 12448 | -31% | -59% | 12086 | -33% | -63% | 17% of 12541 | +104% |
| yes | 4629 | 4626 | -17% | -6% | 4603 | -30% | -28% | 4514 | -33% | -42% | 21% of 4626 | +19857% |
