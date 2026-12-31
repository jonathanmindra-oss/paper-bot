# Coin tracker

Updated 2026-12-31 22:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 21144 (each once, at first sight)
- Scam filter: 14431 pass, 6713 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5460 | 5454 | -19% | -12% | 5422 | -32% | -43% | 5328 | -35% | -60% | 24% of 5454 | +17568% |
| soltracker | 14783 | 14758 | -19% | -50% | 14694 | -33% | -59% | 14381 | -37% | -64% | 15% of 14765 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 21144 | 21109 | -18% | -44% | 21013 | -32% | -58% | 20611 | -36% | -63% | 19% of 21120 | +4606% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6713 | 6702 | -15% | -41% | 6680 | -40% | -60% | 6552 | -43% | -65% | 23% of 6706 | +13734% |
| pass | 14431 | 14407 | -20% | -44% | 14333 | -28% | -56% | 14059 | -33% | -62% | 17% of 14414 | +350% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16461 | 16435 | -20% | -51% | 16363 | -34% | -60% | 16031 | -38% | -65% | 17% of 16443 | +99% |
| yes | 4683 | 4674 | -11% | -2% | 4650 | -24% | -12% | 4580 | -27% | -22% | 25% of 4677 | +20468% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15658 | 15629 | -18% | -48% | 15565 | -32% | -58% | 15257 | -36% | -63% | 17% of 15640 | +99% |
| yes | 5460 | 5454 | -19% | -12% | 5422 | -32% | -43% | 5328 | -35% | -60% | 24% of 5454 | +17568% |
