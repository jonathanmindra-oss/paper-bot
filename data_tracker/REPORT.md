# Coin tracker

Updated 2027-01-01 11:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 21381 (each once, at first sight)
- Scam filter: 14600 pass, 6781 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5518 | 5515 | -19% | -13% | 5496 | -32% | -44% | 5392 | -36% | -61% | 24% of 5515 | +17332% |
| soltracker | 14964 | 14946 | -19% | -50% | 14872 | -33% | -59% | 14613 | -37% | -64% | 15% of 14953 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 21381 | 21356 | -18% | -44% | 21263 | -32% | -57% | 20903 | -36% | -63% | 19% of 21367 | +4552% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6781 | 6773 | -15% | -40% | 6755 | -40% | -60% | 6641 | -43% | -65% | 23% of 6777 | +13582% |
| pass | 14600 | 14583 | -20% | -44% | 14508 | -29% | -56% | 14262 | -33% | -62% | 17% of 14590 | +347% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16659 | 16639 | -20% | -51% | 16560 | -34% | -60% | 16274 | -38% | -65% | 17% of 16647 | +98% |
| yes | 4722 | 4717 | -12% | -2% | 4703 | -25% | -13% | 4629 | -28% | -24% | 25% of 4720 | +20238% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15837 | 15815 | -18% | -48% | 15741 | -32% | -58% | 15485 | -36% | -63% | 17% of 15826 | +98% |
| yes | 5518 | 5515 | -19% | -13% | 5496 | -32% | -44% | 5392 | -36% | -61% | 24% of 5515 | +17332% |
