# Coin tracker

Updated 2027-01-01 03:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 21254 (each once, at first sight)
- Scam filter: 14503 pass, 6751 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5490 | 5487 | -19% | -13% | 5454 | -32% | -44% | 5358 | -35% | -60% | 24% of 5487 | +17465% |
| soltracker | 14865 | 14845 | -19% | -50% | 14774 | -33% | -59% | 14483 | -37% | -64% | 15% of 14852 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 21254 | 21227 | -19% | -44% | 21125 | -32% | -57% | 20742 | -36% | -63% | 19% of 21238 | +4581% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6751 | 6738 | -15% | -41% | 6706 | -40% | -60% | 6583 | -43% | -65% | 23% of 6742 | +13681% |
| pass | 14503 | 14489 | -20% | -44% | 14419 | -29% | -56% | 14159 | -33% | -62% | 17% of 14496 | +348% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16551 | 16529 | -20% | -51% | 16451 | -34% | -60% | 16137 | -38% | -65% | 17% of 16537 | +98% |
| yes | 4703 | 4698 | -12% | -2% | 4674 | -25% | -13% | 4605 | -28% | -23% | 25% of 4701 | +20364% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15738 | 15714 | -18% | -48% | 15645 | -32% | -58% | 15358 | -36% | -63% | 17% of 15725 | +99% |
| yes | 5490 | 5487 | -19% | -13% | 5454 | -32% | -44% | 5358 | -35% | -60% | 24% of 5487 | +17465% |
