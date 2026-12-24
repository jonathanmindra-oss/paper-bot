# Coin tracker

Updated 2026-12-24 04:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 16610 (each once, at first sight)
- Scam filter: 11552 pass, 5058 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4511 | 4508 | -17% | -6% | 4471 | -29% | -25% | 4379 | -33% | -40% | 21% of 4508 | +20441% |
| soltracker | 11139 | 11106 | -18% | -51% | 10978 | -31% | -60% | 10584 | -34% | -64% | 16% of 11113 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 16610 | 16570 | -17% | -42% | 16407 | -30% | -57% | 15923 | -33% | -62% | 18% of 16581 | +5645% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5058 | 5041 | -13% | -36% | 4982 | -38% | -60% | 4796 | -39% | -65% | 23% of 5045 | +18384% |
| pass | 11552 | 11529 | -19% | -43% | 11425 | -26% | -56% | 11127 | -30% | -61% | 16% of 11536 | +89% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 12581 | 12547 | -19% | -51% | 12406 | -32% | -61% | 11985 | -35% | -65% | 17% of 12555 | +105% |
| yes | 4029 | 4023 | -10% | -1% | 4001 | -22% | -8% | 3938 | -26% | -16% | 23% of 4026 | +22829% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12073 | 12036 | -17% | -48% | 11910 | -30% | -59% | 11518 | -33% | -63% | 17% of 12047 | +104% |
| yes | 4511 | 4508 | -17% | -6% | 4471 | -29% | -25% | 4379 | -33% | -40% | 21% of 4508 | +20441% |
