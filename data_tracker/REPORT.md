# Coin tracker

Updated 2027-01-01 06:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 21297 (each once, at first sight)
- Scam filter: 14533 pass, 6764 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5503 | 5498 | -19% | -13% | 5476 | -32% | -44% | 5371 | -36% | -61% | 24% of 5498 | +17395% |
| soltracker | 14895 | 14872 | -19% | -50% | 14813 | -33% | -59% | 14511 | -37% | -64% | 15% of 14879 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 21297 | 21265 | -18% | -44% | 21185 | -32% | -58% | 20783 | -36% | -63% | 19% of 21276 | +4569% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6764 | 6755 | -15% | -40% | 6722 | -40% | -60% | 6594 | -43% | -65% | 23% of 6759 | +13649% |
| pass | 14533 | 14510 | -20% | -44% | 14463 | -29% | -56% | 14189 | -33% | -62% | 17% of 14517 | +347% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16585 | 16560 | -20% | -51% | 16495 | -35% | -60% | 16169 | -38% | -65% | 17% of 16568 | +98% |
| yes | 4712 | 4705 | -12% | -2% | 4690 | -25% | -13% | 4614 | -28% | -23% | 25% of 4708 | +20294% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15768 | 15741 | -18% | -48% | 15683 | -32% | -58% | 15386 | -36% | -63% | 17% of 15752 | +98% |
| yes | 5503 | 5498 | -19% | -13% | 5476 | -32% | -44% | 5371 | -36% | -61% | 24% of 5498 | +17395% |
