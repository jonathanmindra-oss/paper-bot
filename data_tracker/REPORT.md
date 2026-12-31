# Coin tracker

Updated 2026-12-31 13:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20966 (each once, at first sight)
- Scam filter: 14300 pass, 6666 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5408 | 5401 | -18% | -12% | 5378 | -32% | -42% | 5269 | -35% | -59% | 23% of 5401 | +17711% |
| soltracker | 14656 | 14632 | -19% | -51% | 14549 | -33% | -60% | 14216 | -37% | -64% | 15% of 14639 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20966 | 20931 | -18% | -44% | 20827 | -32% | -58% | 20391 | -36% | -63% | 18% of 20942 | +4646% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6666 | 6650 | -15% | -41% | 6609 | -40% | -60% | 6480 | -43% | -65% | 23% of 6654 | +13881% |
| pass | 14300 | 14281 | -20% | -44% | 14218 | -28% | -56% | 13911 | -33% | -62% | 16% of 14288 | +352% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16322 | 16295 | -20% | -51% | 16210 | -34% | -60% | 15851 | -38% | -65% | 17% of 16303 | +99% |
| yes | 4644 | 4636 | -11% | -2% | 4617 | -25% | -12% | 4540 | -27% | -22% | 25% of 4639 | +20614% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15532 | 15504 | -18% | -48% | 15423 | -32% | -58% | 15096 | -36% | -63% | 17% of 15515 | +99% |
| yes | 5408 | 5401 | -18% | -12% | 5378 | -32% | -42% | 5269 | -35% | -59% | 23% of 5401 | +17711% |
