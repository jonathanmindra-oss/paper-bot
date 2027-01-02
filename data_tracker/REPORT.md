# Coin tracker

Updated 2027-01-02 06:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 21909 (each once, at first sight)
- Scam filter: 14982 pass, 6927 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5640 | 5635 | -19% | -13% | 5608 | -32% | -45% | 5503 | -36% | -62% | 24% of 5635 | +16988% |
| soltracker | 15380 | 15356 | -19% | -50% | 15253 | -33% | -59% | 14891 | -37% | -64% | 15% of 15363 | +100% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 21909 | 21877 | -18% | -43% | 21751 | -32% | -57% | 21289 | -36% | -63% | 19% of 21888 | +4452% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6927 | 6914 | -15% | -40% | 6872 | -40% | -60% | 6761 | -43% | -65% | 23% of 6918 | +13352% |
| pass | 14982 | 14963 | -20% | -44% | 14879 | -29% | -56% | 14528 | -33% | -62% | 17% of 14970 | +340% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 17099 | 17074 | -20% | -50% | 16971 | -34% | -60% | 16580 | -38% | -64% | 17% of 17082 | +98% |
| yes | 4810 | 4803 | -11% | -2% | 4780 | -25% | -13% | 4709 | -28% | -25% | 26% of 4806 | +19914% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 16243 | 16216 | -18% | -48% | 16117 | -32% | -58% | 15760 | -36% | -63% | 17% of 16227 | +98% |
| yes | 5640 | 5635 | -19% | -13% | 5608 | -32% | -45% | 5503 | -36% | -62% | 24% of 5635 | +16988% |
