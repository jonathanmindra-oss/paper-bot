# Coin tracker

Updated 2026-12-24 02:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 16565 (each once, at first sight)
- Scam filter: 11527 pass, 5038 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4507 | 4498 | -17% | -6% | 4457 | -29% | -25% | 4373 | -32% | -40% | 21% of 4498 | +20505% |
| soltracker | 11098 | 11067 | -18% | -51% | 10937 | -31% | -60% | 10532 | -34% | -64% | 16% of 11074 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 16565 | 16521 | -17% | -42% | 16352 | -30% | -57% | 15865 | -33% | -62% | 18% of 16532 | +5664% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5038 | 5023 | -13% | -36% | 4962 | -38% | -60% | 4775 | -39% | -65% | 23% of 5027 | +18458% |
| pass | 11527 | 11498 | -19% | -43% | 11390 | -26% | -56% | 11090 | -30% | -61% | 16% of 11505 | +89% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 12540 | 12505 | -19% | -51% | 12362 | -32% | -61% | 11930 | -35% | -65% | 17% of 12513 | +105% |
| yes | 4025 | 4016 | -10% | -1% | 3990 | -22% | -8% | 3935 | -26% | -16% | 23% of 4019 | +22891% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12032 | 11997 | -17% | -48% | 11869 | -30% | -59% | 11466 | -33% | -63% | 17% of 12008 | +105% |
| yes | 4507 | 4498 | -17% | -6% | 4457 | -29% | -25% | 4373 | -32% | -40% | 21% of 4498 | +20505% |
