# Coin tracker

Updated 2026-12-31 11:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20913 (each once, at first sight)
- Scam filter: 14268 pass, 6645 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5394 | 5390 | -18% | -12% | 5368 | -32% | -42% | 5258 | -35% | -59% | 23% of 5390 | +17744% |
| soltracker | 14617 | 14591 | -19% | -51% | 14500 | -34% | -60% | 14175 | -37% | -64% | 16% of 14598 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20913 | 20879 | -18% | -44% | 20769 | -32% | -58% | 20339 | -36% | -63% | 18% of 20890 | +4658% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6645 | 6630 | -15% | -41% | 6588 | -40% | -60% | 6461 | -43% | -65% | 23% of 6634 | +13925% |
| pass | 14268 | 14249 | -20% | -44% | 14181 | -29% | -56% | 13878 | -33% | -62% | 16% of 14256 | +352% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16279 | 16252 | -20% | -51% | 16156 | -35% | -60% | 15807 | -38% | -65% | 17% of 16260 | +98% |
| yes | 4634 | 4627 | -11% | -2% | 4613 | -25% | -12% | 4532 | -27% | -22% | 25% of 4630 | +20632% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15493 | 15463 | -18% | -48% | 15375 | -33% | -58% | 15055 | -36% | -63% | 17% of 15474 | +98% |
| yes | 5394 | 5390 | -18% | -12% | 5368 | -32% | -42% | 5258 | -35% | -59% | 23% of 5390 | +17744% |
