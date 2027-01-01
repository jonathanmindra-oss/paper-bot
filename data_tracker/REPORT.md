# Coin tracker

Updated 2027-01-01 10:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 21368 (each once, at first sight)
- Scam filter: 14591 pass, 6777 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5516 | 5513 | -19% | -13% | 5494 | -32% | -44% | 5390 | -36% | -61% | 24% of 5513 | +17339% |
| soltracker | 14953 | 14929 | -19% | -50% | 14867 | -33% | -59% | 14594 | -37% | -64% | 15% of 14936 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 21368 | 21337 | -18% | -44% | 21256 | -32% | -57% | 20882 | -36% | -63% | 19% of 21348 | +4554% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6777 | 6769 | -15% | -40% | 6751 | -40% | -60% | 6631 | -43% | -65% | 23% of 6773 | +13590% |
| pass | 14591 | 14568 | -20% | -44% | 14505 | -29% | -56% | 14251 | -33% | -62% | 17% of 14575 | +347% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16648 | 16623 | -20% | -51% | 16554 | -34% | -60% | 16255 | -38% | -65% | 17% of 16631 | +98% |
| yes | 4720 | 4714 | -12% | -2% | 4702 | -25% | -13% | 4627 | -28% | -24% | 25% of 4717 | +20243% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15826 | 15798 | -18% | -48% | 15736 | -32% | -58% | 15466 | -36% | -63% | 17% of 15809 | +98% |
| yes | 5516 | 5513 | -19% | -13% | 5494 | -32% | -44% | 5390 | -36% | -61% | 24% of 5513 | +17339% |
