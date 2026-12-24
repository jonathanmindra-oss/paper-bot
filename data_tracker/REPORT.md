# Coin tracker

Updated 2026-12-24 01:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 16520 (each once, at first sight)
- Scam filter: 11496 pass, 5024 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4496 | 4487 | -17% | -6% | 4441 | -29% | -24% | 4359 | -32% | -39% | 21% of 4487 | +20578% |
| soltracker | 11064 | 11020 | -18% | -51% | 10872 | -31% | -60% | 10493 | -33% | -64% | 16% of 11027 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 16520 | 16463 | -17% | -42% | 16272 | -30% | -57% | 15812 | -33% | -62% | 18% of 16474 | +5691% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5024 | 4999 | -13% | -36% | 4924 | -38% | -60% | 4754 | -39% | -65% | 23% of 5003 | +18599% |
| pass | 11496 | 11464 | -19% | -43% | 11348 | -26% | -56% | 11058 | -30% | -61% | 16% of 11471 | +89% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 12501 | 12452 | -19% | -51% | 12294 | -32% | -61% | 11888 | -35% | -65% | 17% of 12460 | +105% |
| yes | 4019 | 4011 | -10% | -1% | 3978 | -22% | -8% | 3924 | -26% | -16% | 23% of 4014 | +22960% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 11998 | 11950 | -17% | -48% | 11805 | -30% | -59% | 11427 | -33% | -63% | 17% of 11961 | +105% |
| yes | 4496 | 4487 | -17% | -6% | 4441 | -29% | -24% | 4359 | -32% | -39% | 21% of 4487 | +20578% |
