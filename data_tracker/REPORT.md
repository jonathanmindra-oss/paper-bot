# Coin tracker

Updated 2027-01-01 13:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 21422 (each once, at first sight)
- Scam filter: 14634 pass, 6788 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5522 | 5520 | -19% | -13% | 5510 | -32% | -44% | 5404 | -36% | -61% | 24% of 5520 | +17289% |
| soltracker | 15001 | 14982 | -19% | -50% | 14903 | -33% | -59% | 14646 | -37% | -64% | 15% of 14989 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 21422 | 21397 | -18% | -43% | 21308 | -32% | -57% | 20948 | -36% | -63% | 19% of 21408 | +4543% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6788 | 6781 | -15% | -40% | 6763 | -40% | -60% | 6659 | -43% | -65% | 23% of 6785 | +13566% |
| pass | 14634 | 14616 | -20% | -44% | 14545 | -29% | -56% | 14289 | -33% | -62% | 17% of 14623 | +346% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16698 | 16677 | -20% | -51% | 16596 | -34% | -60% | 16310 | -38% | -65% | 17% of 16685 | +98% |
| yes | 4724 | 4720 | -12% | -2% | 4712 | -25% | -13% | 4638 | -28% | -23% | 25% of 4723 | +20200% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15874 | 15851 | -18% | -48% | 15772 | -32% | -58% | 15518 | -36% | -63% | 17% of 15862 | +98% |
| yes | 5522 | 5520 | -19% | -13% | 5510 | -32% | -44% | 5404 | -36% | -61% | 24% of 5520 | +17289% |
