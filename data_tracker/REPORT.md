# Coin tracker

Updated 2027-01-01 04:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 21270 (each once, at first sight)
- Scam filter: 14511 pass, 6759 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5494 | 5490 | -19% | -13% | 5463 | -32% | -44% | 5365 | -36% | -61% | 24% of 5490 | +17437% |
| soltracker | 14877 | 14858 | -19% | -50% | 14784 | -33% | -59% | 14497 | -37% | -64% | 15% of 14865 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 21270 | 21243 | -19% | -44% | 21144 | -32% | -58% | 20763 | -36% | -63% | 19% of 21254 | +4577% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6759 | 6747 | -15% | -40% | 6712 | -40% | -60% | 6588 | -43% | -65% | 23% of 6751 | +13669% |
| pass | 14511 | 14496 | -20% | -44% | 14432 | -29% | -56% | 14175 | -33% | -62% | 17% of 14503 | +348% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16565 | 16543 | -20% | -51% | 16462 | -34% | -60% | 16151 | -38% | -65% | 17% of 16551 | +98% |
| yes | 4705 | 4700 | -12% | -2% | 4682 | -25% | -13% | 4612 | -28% | -23% | 25% of 4703 | +20329% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15750 | 15727 | -18% | -48% | 15655 | -32% | -58% | 15372 | -36% | -63% | 17% of 15738 | +98% |
| yes | 5494 | 5490 | -19% | -13% | 5463 | -32% | -44% | 5365 | -36% | -61% | 24% of 5490 | +17437% |
