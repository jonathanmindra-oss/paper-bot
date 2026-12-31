# Coin tracker

Updated 2026-12-31 14:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20991 (each once, at first sight)
- Scam filter: 14316 pass, 6675 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5411 | 5408 | -18% | -12% | 5383 | -32% | -42% | 5271 | -35% | -59% | 23% of 5408 | +17694% |
| soltracker | 14678 | 14649 | -19% | -51% | 14568 | -33% | -60% | 14228 | -37% | -64% | 16% of 14656 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20991 | 20955 | -18% | -44% | 20850 | -32% | -58% | 20405 | -36% | -63% | 18% of 20966 | +4641% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6675 | 6662 | -15% | -41% | 6619 | -40% | -60% | 6487 | -43% | -65% | 23% of 6666 | +13860% |
| pass | 14316 | 14293 | -20% | -44% | 14231 | -28% | -56% | 13918 | -33% | -62% | 16% of 14300 | +352% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16345 | 16314 | -20% | -51% | 16229 | -34% | -60% | 15864 | -38% | -65% | 17% of 16322 | +99% |
| yes | 4646 | 4641 | -11% | -2% | 4621 | -25% | -12% | 4541 | -27% | -22% | 25% of 4644 | +20596% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15554 | 15521 | -18% | -48% | 15441 | -32% | -58% | 15108 | -36% | -63% | 17% of 15532 | +99% |
| yes | 5411 | 5408 | -18% | -12% | 5383 | -32% | -42% | 5271 | -35% | -59% | 23% of 5408 | +17694% |
