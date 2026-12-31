# Coin tracker

Updated 2026-12-31 18:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 21061 (each once, at first sight)
- Scam filter: 14365 pass, 6696 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5433 | 5425 | -18% | -12% | 5396 | -32% | -42% | 5295 | -35% | -59% | 23% of 5425 | +17652% |
| soltracker | 14727 | 14701 | -19% | -50% | 14626 | -33% | -59% | 14290 | -37% | -64% | 15% of 14708 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 21061 | 21023 | -18% | -44% | 20920 | -32% | -58% | 20490 | -36% | -63% | 18% of 21034 | +4626% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6696 | 6682 | -15% | -41% | 6648 | -40% | -60% | 6513 | -43% | -65% | 23% of 6686 | +13800% |
| pass | 14365 | 14341 | -20% | -44% | 14272 | -28% | -56% | 13977 | -33% | -62% | 16% of 14348 | +351% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16400 | 16370 | -20% | -51% | 16287 | -34% | -60% | 15933 | -38% | -65% | 17% of 16378 | +98% |
| yes | 4661 | 4653 | -11% | -2% | 4633 | -24% | -12% | 4557 | -27% | -22% | 25% of 4656 | +20543% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15602 | 15572 | -18% | -48% | 15498 | -32% | -58% | 15169 | -36% | -63% | 17% of 15583 | +99% |
| yes | 5433 | 5425 | -18% | -12% | 5396 | -32% | -42% | 5295 | -35% | -59% | 23% of 5425 | +17652% |
