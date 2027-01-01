# Coin tracker

Updated 2027-01-01 23:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 21742 (each once, at first sight)
- Scam filter: 14869 pass, 6873 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5604 | 5594 | -19% | -13% | 5545 | -32% | -45% | 5470 | -36% | -62% | 24% of 5594 | +17180% |
| soltracker | 15244 | 15223 | -19% | -50% | 15099 | -33% | -59% | 14801 | -37% | -64% | 15% of 15230 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 21742 | 21707 | -18% | -43% | 21538 | -32% | -57% | 21168 | -36% | -63% | 18% of 21718 | +4495% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6873 | 6859 | -15% | -40% | 6812 | -40% | -60% | 6718 | -43% | -65% | 23% of 6863 | +13469% |
| pass | 14869 | 14848 | -20% | -44% | 14726 | -28% | -56% | 14450 | -33% | -62% | 16% of 14855 | +343% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16961 | 16937 | -20% | -51% | 16803 | -34% | -60% | 16481 | -39% | -64% | 16% of 16945 | +98% |
| yes | 4781 | 4770 | -11% | -2% | 4735 | -25% | -13% | 4687 | -28% | -24% | 25% of 4773 | +20102% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 16112 | 16087 | -18% | -48% | 15967 | -32% | -58% | 15672 | -36% | -63% | 17% of 16098 | +98% |
| yes | 5604 | 5594 | -19% | -13% | 5545 | -32% | -45% | 5470 | -36% | -62% | 24% of 5594 | +17180% |
