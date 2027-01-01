# Coin tracker

Updated 2027-01-01 22:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 21718 (each once, at first sight)
- Scam filter: 14855 pass, 6863 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5594 | 5585 | -19% | -13% | 5540 | -32% | -45% | 5465 | -36% | -62% | 24% of 5585 | +17196% |
| soltracker | 15230 | 15191 | -19% | -50% | 15071 | -33% | -59% | 14785 | -37% | -64% | 15% of 15198 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 21718 | 21668 | -18% | -43% | 21505 | -32% | -57% | 21147 | -36% | -63% | 18% of 21679 | +4502% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6863 | 6849 | -15% | -40% | 6805 | -40% | -60% | 6713 | -43% | -65% | 23% of 6853 | +13483% |
| pass | 14855 | 14819 | -20% | -44% | 14700 | -28% | -56% | 14434 | -33% | -62% | 16% of 14826 | +344% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16945 | 16903 | -20% | -51% | 16774 | -34% | -60% | 16464 | -39% | -64% | 17% of 16911 | +98% |
| yes | 4773 | 4765 | -11% | -2% | 4731 | -25% | -13% | 4683 | -28% | -24% | 25% of 4768 | +20119% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 16098 | 16057 | -18% | -48% | 15939 | -32% | -58% | 15656 | -36% | -63% | 17% of 16068 | +98% |
| yes | 5594 | 5585 | -19% | -13% | 5540 | -32% | -45% | 5465 | -36% | -62% | 24% of 5585 | +17196% |
