# Coin tracker

Updated 2027-01-01 05:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 21275 (each once, at first sight)
- Scam filter: 14516 pass, 6759 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5497 | 5492 | -19% | -13% | 5470 | -32% | -44% | 5367 | -36% | -61% | 24% of 5492 | +17414% |
| soltracker | 14879 | 14865 | -19% | -50% | 14792 | -33% | -59% | 14497 | -37% | -64% | 15% of 14872 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 21275 | 21252 | -19% | -44% | 21159 | -32% | -58% | 20765 | -36% | -63% | 19% of 21263 | +4574% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6759 | 6751 | -15% | -40% | 6716 | -40% | -60% | 6588 | -43% | -65% | 23% of 6755 | +13661% |
| pass | 14516 | 14501 | -20% | -44% | 14443 | -29% | -56% | 14177 | -33% | -62% | 17% of 14508 | +348% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16568 | 16551 | -20% | -51% | 16473 | -34% | -60% | 16152 | -38% | -65% | 17% of 16559 | +98% |
| yes | 4707 | 4701 | -12% | -2% | 4686 | -25% | -13% | 4613 | -28% | -23% | 25% of 4704 | +20312% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15752 | 15734 | -18% | -48% | 15663 | -32% | -58% | 15372 | -36% | -63% | 17% of 15745 | +98% |
| yes | 5497 | 5492 | -19% | -13% | 5470 | -32% | -44% | 5367 | -36% | -61% | 24% of 5492 | +17414% |
