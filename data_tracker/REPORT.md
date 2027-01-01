# Coin tracker

Updated 2027-01-01 00:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 21204 (each once, at first sight)
- Scam filter: 14475 pass, 6729 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5481 | 5473 | -19% | -13% | 5437 | -32% | -43% | 5344 | -35% | -60% | 24% of 5473 | +17520% |
| soltracker | 14823 | 14798 | -19% | -50% | 14728 | -33% | -59% | 14431 | -37% | -64% | 15% of 14805 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 21204 | 21168 | -19% | -44% | 21062 | -32% | -58% | 20676 | -36% | -63% | 19% of 21179 | +4595% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6729 | 6718 | -15% | -41% | 6693 | -40% | -60% | 6562 | -43% | -65% | 23% of 6722 | +13708% |
| pass | 14475 | 14450 | -20% | -44% | 14369 | -29% | -56% | 14114 | -33% | -62% | 17% of 14457 | +349% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16506 | 16479 | -21% | -51% | 16402 | -34% | -60% | 16084 | -38% | -65% | 17% of 16487 | +98% |
| yes | 4698 | 4689 | -12% | -2% | 4660 | -24% | -13% | 4592 | -28% | -23% | 25% of 4692 | +20424% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15697 | 15669 | -18% | -48% | 15599 | -32% | -58% | 15306 | -36% | -63% | 17% of 15680 | +99% |
| yes | 5481 | 5473 | -19% | -13% | 5437 | -32% | -43% | 5344 | -35% | -60% | 24% of 5473 | +17520% |
