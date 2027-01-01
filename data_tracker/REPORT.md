# Coin tracker

Updated 2027-01-01 08:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 21337 (each once, at first sight)
- Scam filter: 14567 pass, 6770 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5513 | 5510 | -19% | -13% | 5487 | -32% | -44% | 5382 | -36% | -61% | 24% of 5510 | +17361% |
| soltracker | 14925 | 14901 | -19% | -50% | 14847 | -33% | -59% | 14558 | -37% | -64% | 15% of 14908 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 21337 | 21306 | -18% | -44% | 21229 | -32% | -58% | 20840 | -36% | -63% | 19% of 21317 | +4559% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6770 | 6763 | -15% | -40% | 6738 | -40% | -60% | 6614 | -43% | -65% | 23% of 6767 | +13616% |
| pass | 14567 | 14543 | -20% | -44% | 14491 | -29% | -56% | 14226 | -33% | -62% | 17% of 14550 | +347% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16620 | 16594 | -20% | -51% | 16531 | -34% | -60% | 16220 | -38% | -65% | 17% of 16602 | +98% |
| yes | 4717 | 4712 | -12% | -2% | 4698 | -25% | -13% | 4620 | -28% | -23% | 25% of 4715 | +20260% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15798 | 15770 | -18% | -48% | 15716 | -32% | -58% | 15432 | -36% | -63% | 17% of 15781 | +98% |
| yes | 5513 | 5510 | -19% | -13% | 5487 | -32% | -44% | 5382 | -36% | -61% | 24% of 5510 | +17361% |
