# Coin tracker

Updated 2026-12-31 04:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20773 (each once, at first sight)
- Scam filter: 14182 pass, 6591 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5367 | 5360 | -18% | -12% | 5332 | -32% | -41% | 5240 | -35% | -58% | 23% of 5360 | +17863% |
| soltracker | 14501 | 14480 | -20% | -51% | 14391 | -34% | -60% | 14056 | -37% | -64% | 16% of 14487 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20773 | 20741 | -18% | -44% | 20624 | -32% | -58% | 20204 | -36% | -63% | 18% of 20752 | +4690% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6591 | 6582 | -15% | -41% | 6554 | -40% | -60% | 6407 | -43% | -65% | 23% of 6586 | +13997% |
| pass | 14182 | 14159 | -20% | -44% | 14070 | -29% | -56% | 13797 | -32% | -62% | 16% of 14166 | +354% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16157 | 16135 | -21% | -51% | 16042 | -35% | -60% | 15683 | -38% | -65% | 17% of 16143 | +98% |
| yes | 4616 | 4606 | -11% | -2% | 4582 | -24% | -12% | 4521 | -27% | -21% | 25% of 4609 | +20771% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15380 | 15355 | -18% | -48% | 15266 | -33% | -58% | 14938 | -36% | -63% | 17% of 15366 | +98% |
| yes | 5367 | 5360 | -18% | -12% | 5332 | -32% | -41% | 5240 | -35% | -58% | 23% of 5360 | +17863% |
