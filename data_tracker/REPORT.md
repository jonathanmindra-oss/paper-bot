# Coin tracker

Updated 2026-12-31 14:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20979 (each once, at first sight)
- Scam filter: 14308 pass, 6671 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5410 | 5405 | -18% | -12% | 5382 | -32% | -42% | 5270 | -35% | -59% | 23% of 5405 | +17698% |
| soltracker | 14667 | 14643 | -19% | -51% | 14557 | -33% | -60% | 14228 | -37% | -64% | 16% of 14650 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20979 | 20946 | -18% | -44% | 20839 | -32% | -58% | 20404 | -36% | -63% | 18% of 20957 | +4643% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6671 | 6658 | -15% | -41% | 6613 | -40% | -60% | 6487 | -43% | -65% | 23% of 6662 | +13873% |
| pass | 14308 | 14288 | -20% | -44% | 14226 | -28% | -56% | 13917 | -33% | -62% | 16% of 14295 | +352% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16334 | 16308 | -20% | -51% | 16219 | -34% | -60% | 15864 | -38% | -65% | 17% of 16316 | +99% |
| yes | 4645 | 4638 | -11% | -2% | 4620 | -25% | -12% | 4540 | -27% | -22% | 25% of 4641 | +20600% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15543 | 15515 | -18% | -48% | 15431 | -32% | -58% | 15108 | -36% | -63% | 17% of 15526 | +99% |
| yes | 5410 | 5405 | -18% | -12% | 5382 | -32% | -42% | 5270 | -35% | -59% | 23% of 5405 | +17698% |
