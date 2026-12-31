# Coin tracker

Updated 2026-12-31 06:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20803 (each once, at first sight)
- Scam filter: 14203 pass, 6600 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5373 | 5368 | -18% | -12% | 5341 | -32% | -41% | 5242 | -35% | -58% | 23% of 5368 | +17833% |
| soltracker | 14526 | 14498 | -19% | -51% | 14416 | -34% | -60% | 14087 | -37% | -64% | 16% of 14505 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20803 | 20767 | -18% | -44% | 20658 | -32% | -58% | 20236 | -36% | -63% | 19% of 20778 | +4683% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6600 | 6588 | -15% | -41% | 6561 | -40% | -60% | 6418 | -43% | -65% | 23% of 6592 | +13982% |
| pass | 14203 | 14179 | -20% | -44% | 14097 | -29% | -56% | 13818 | -32% | -62% | 16% of 14186 | +354% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16186 | 16154 | -21% | -51% | 16068 | -35% | -60% | 15714 | -38% | -65% | 17% of 16162 | +98% |
| yes | 4617 | 4613 | -11% | -2% | 4590 | -24% | -12% | 4522 | -27% | -21% | 25% of 4616 | +20735% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15404 | 15373 | -18% | -48% | 15291 | -33% | -58% | 14968 | -36% | -63% | 17% of 15384 | +98% |
| yes | 5373 | 5368 | -18% | -12% | 5341 | -32% | -41% | 5242 | -35% | -58% | 23% of 5368 | +17833% |
