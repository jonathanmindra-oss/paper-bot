# Coin tracker

Updated 2026-12-31 10:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20902 (each once, at first sight)
- Scam filter: 14263 pass, 6639 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5392 | 5389 | -18% | -12% | 5366 | -32% | -42% | 5255 | -35% | -58% | 23% of 5389 | +17750% |
| soltracker | 14608 | 14591 | -19% | -51% | 14496 | -34% | -60% | 14168 | -37% | -64% | 16% of 14598 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20902 | 20878 | -18% | -44% | 20763 | -32% | -58% | 20329 | -36% | -63% | 18% of 20889 | +4660% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6639 | 6629 | -15% | -41% | 6587 | -40% | -60% | 6459 | -43% | -65% | 23% of 6633 | +13927% |
| pass | 14263 | 14249 | -20% | -44% | 14176 | -29% | -56% | 13870 | -32% | -62% | 16% of 14256 | +352% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16270 | 16252 | -20% | -51% | 16151 | -35% | -60% | 15797 | -38% | -65% | 17% of 16260 | +98% |
| yes | 4632 | 4626 | -11% | -2% | 4612 | -25% | -12% | 4532 | -27% | -22% | 25% of 4629 | +20636% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15484 | 15463 | -18% | -48% | 15371 | -33% | -58% | 15048 | -36% | -63% | 17% of 15474 | +98% |
| yes | 5392 | 5389 | -18% | -12% | 5366 | -32% | -42% | 5255 | -35% | -58% | 23% of 5389 | +17750% |
