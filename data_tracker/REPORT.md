# Coin tracker

Updated 2026-12-31 09:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20860 (each once, at first sight)
- Scam filter: 14237 pass, 6623 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5384 | 5378 | -18% | -12% | 5357 | -32% | -42% | 5251 | -35% | -58% | 23% of 5378 | +17780% |
| soltracker | 14573 | 14547 | -19% | -51% | 14474 | -34% | -60% | 14134 | -37% | -64% | 16% of 14554 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20860 | 20825 | -18% | -44% | 20732 | -32% | -58% | 20292 | -36% | -63% | 18% of 20836 | +4666% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6623 | 6609 | -15% | -41% | 6580 | -40% | -60% | 6444 | -43% | -65% | 23% of 6613 | +13942% |
| pass | 14237 | 14216 | -20% | -44% | 14152 | -29% | -56% | 13848 | -32% | -62% | 16% of 14223 | +353% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16235 | 16208 | -20% | -51% | 16128 | -35% | -60% | 15762 | -38% | -65% | 17% of 16216 | +98% |
| yes | 4625 | 4617 | -11% | -2% | 4604 | -24% | -12% | 4530 | -27% | -22% | 25% of 4620 | +20672% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15450 | 15421 | -18% | -48% | 15349 | -33% | -58% | 15015 | -36% | -63% | 17% of 15432 | +98% |
| yes | 5384 | 5378 | -18% | -12% | 5357 | -32% | -42% | 5251 | -35% | -58% | 23% of 5378 | +17780% |
