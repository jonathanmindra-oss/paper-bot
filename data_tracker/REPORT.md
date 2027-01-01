# Coin tracker

Updated 2027-01-01 19:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 21603 (each once, at first sight)
- Scam filter: 14773 pass, 6830 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5565 | 5555 | -19% | -13% | 5522 | -32% | -44% | 5441 | -36% | -61% | 24% of 5555 | +17251% |
| soltracker | 15140 | 15111 | -19% | -50% | 14996 | -33% | -59% | 14737 | -37% | -64% | 15% of 15118 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 21603 | 21560 | -18% | -44% | 21413 | -32% | -57% | 21075 | -36% | -63% | 18% of 21571 | +4521% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6830 | 6818 | -15% | -40% | 6784 | -40% | -60% | 6694 | -43% | -65% | 23% of 6822 | +13525% |
| pass | 14773 | 14742 | -20% | -44% | 14629 | -28% | -56% | 14381 | -33% | -62% | 16% of 14749 | +345% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16849 | 16818 | -20% | -51% | 16692 | -34% | -60% | 16412 | -39% | -65% | 17% of 16826 | +98% |
| yes | 4754 | 4742 | -12% | -2% | 4721 | -25% | -13% | 4663 | -28% | -24% | 25% of 4745 | +20162% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 16012 | 15979 | -18% | -48% | 15865 | -32% | -58% | 15608 | -36% | -63% | 17% of 15990 | +98% |
| yes | 5565 | 5555 | -19% | -13% | 5522 | -32% | -44% | 5441 | -36% | -61% | 24% of 5555 | +17251% |
