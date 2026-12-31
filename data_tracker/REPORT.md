# Coin tracker

Updated 2026-12-31 09:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20874 (each once, at first sight)
- Scam filter: 14247 pass, 6627 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5386 | 5380 | -18% | -12% | 5358 | -32% | -42% | 5252 | -35% | -58% | 23% of 5380 | +17777% |
| soltracker | 14586 | 14555 | -19% | -51% | 14474 | -34% | -60% | 14134 | -37% | -64% | 16% of 14562 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20874 | 20835 | -18% | -44% | 20733 | -32% | -58% | 20293 | -36% | -63% | 18% of 20846 | +4666% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6627 | 6613 | -15% | -41% | 6580 | -40% | -60% | 6444 | -43% | -65% | 23% of 6617 | +13942% |
| pass | 14247 | 14222 | -20% | -44% | 14153 | -29% | -56% | 13849 | -32% | -62% | 16% of 14229 | +353% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16248 | 16216 | -20% | -51% | 16128 | -35% | -60% | 15762 | -38% | -65% | 17% of 16224 | +98% |
| yes | 4626 | 4619 | -11% | -2% | 4605 | -24% | -12% | 4531 | -27% | -22% | 25% of 4622 | +20667% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15462 | 15429 | -18% | -48% | 15349 | -33% | -58% | 15015 | -36% | -63% | 17% of 15440 | +98% |
| yes | 5386 | 5380 | -18% | -12% | 5358 | -32% | -42% | 5252 | -35% | -58% | 23% of 5380 | +17777% |
