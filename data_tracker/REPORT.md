# Coin tracker

Updated 2026-12-31 04:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20771 (each once, at first sight)
- Scam filter: 14180 pass, 6591 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5365 | 5358 | -18% | -12% | 5330 | -31% | -41% | 5238 | -36% | -58% | 23% of 5358 | +17870% |
| soltracker | 14501 | 14480 | -20% | -51% | 14391 | -34% | -60% | 14056 | -37% | -64% | 16% of 14487 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20771 | 20739 | -18% | -44% | 20622 | -32% | -58% | 20202 | -36% | -63% | 18% of 20750 | +4691% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6591 | 6582 | -15% | -41% | 6554 | -40% | -60% | 6407 | -43% | -65% | 23% of 6586 | +13997% |
| pass | 14180 | 14157 | -20% | -44% | 14068 | -29% | -56% | 13795 | -33% | -62% | 16% of 14164 | +354% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16156 | 16134 | -21% | -51% | 16041 | -35% | -60% | 15682 | -38% | -65% | 17% of 16142 | +98% |
| yes | 4615 | 4605 | -11% | -2% | 4581 | -24% | -12% | 4520 | -28% | -21% | 25% of 4608 | +20775% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15380 | 15355 | -18% | -48% | 15266 | -33% | -58% | 14938 | -36% | -63% | 17% of 15366 | +98% |
| yes | 5365 | 5358 | -18% | -12% | 5330 | -31% | -41% | 5238 | -36% | -58% | 23% of 5358 | +17870% |
