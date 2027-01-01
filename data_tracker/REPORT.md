# Coin tracker

Updated 2027-01-01 22:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 21702 (each once, at first sight)
- Scam filter: 14842 pass, 6860 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5590 | 5581 | -19% | -13% | 5536 | -32% | -45% | 5459 | -36% | -62% | 24% of 5581 | +17208% |
| soltracker | 15217 | 15179 | -19% | -50% | 15055 | -33% | -59% | 14779 | -37% | -64% | 15% of 15186 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 21702 | 21652 | -18% | -43% | 21485 | -32% | -57% | 21135 | -36% | -63% | 18% of 21663 | +4506% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6860 | 6845 | -15% | -40% | 6801 | -40% | -60% | 6710 | -43% | -65% | 23% of 6849 | +13491% |
| pass | 14842 | 14807 | -20% | -44% | 14684 | -28% | -56% | 14425 | -33% | -62% | 16% of 14814 | +344% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16931 | 16890 | -20% | -51% | 16758 | -34% | -60% | 16456 | -39% | -64% | 17% of 16898 | +98% |
| yes | 4771 | 4762 | -12% | -2% | 4727 | -25% | -13% | 4679 | -28% | -24% | 25% of 4765 | +20136% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 16086 | 16045 | -18% | -48% | 15923 | -32% | -58% | 15650 | -36% | -63% | 17% of 16056 | +98% |
| yes | 5590 | 5581 | -19% | -13% | 5536 | -32% | -45% | 5459 | -36% | -62% | 24% of 5581 | +17208% |
