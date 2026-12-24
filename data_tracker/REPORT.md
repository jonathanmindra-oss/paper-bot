# Coin tracker

Updated 2026-12-24 00:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 16492 (each once, at first sight)
- Scam filter: 11484 pass, 5008 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4493 | 4482 | -17% | -6% | 4441 | -29% | -24% | 4355 | -32% | -39% | 21% of 4482 | +20578% |
| soltracker | 11039 | 11004 | -18% | -51% | 10872 | -31% | -60% | 10493 | -33% | -64% | 16% of 11011 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 16492 | 16443 | -17% | -42% | 16272 | -30% | -57% | 15808 | -33% | -62% | 18% of 16454 | +5691% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5008 | 4989 | -12% | -36% | 4924 | -38% | -60% | 4754 | -39% | -65% | 23% of 4993 | +18599% |
| pass | 11484 | 11454 | -19% | -43% | 11348 | -26% | -56% | 11054 | -30% | -61% | 16% of 11461 | +89% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 12474 | 12435 | -19% | -51% | 12294 | -32% | -61% | 11887 | -35% | -65% | 17% of 12443 | +105% |
| yes | 4018 | 4008 | -10% | -1% | 3978 | -22% | -8% | 3921 | -26% | -16% | 23% of 4011 | +22960% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 11973 | 11935 | -17% | -48% | 11805 | -30% | -59% | 11427 | -33% | -63% | 17% of 11946 | +105% |
| yes | 4493 | 4482 | -17% | -6% | 4441 | -29% | -24% | 4355 | -32% | -39% | 21% of 4482 | +20578% |
