# Coin tracker

Updated 2027-01-01 23:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 21735 (each once, at first sight)
- Scam filter: 14864 pass, 6871 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5597 | 5592 | -19% | -13% | 5544 | -32% | -45% | 5470 | -36% | -62% | 24% of 5592 | +17183% |
| soltracker | 15244 | 15210 | -19% | -50% | 15083 | -33% | -59% | 14793 | -37% | -64% | 15% of 15217 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 21735 | 21693 | -18% | -43% | 21521 | -32% | -57% | 21160 | -36% | -63% | 18% of 21704 | +4499% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6871 | 6856 | -15% | -40% | 6809 | -40% | -60% | 6717 | -43% | -65% | 23% of 6860 | +13475% |
| pass | 14864 | 14837 | -20% | -44% | 14712 | -28% | -56% | 14443 | -33% | -62% | 16% of 14844 | +343% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16960 | 16924 | -20% | -51% | 16787 | -34% | -60% | 16474 | -39% | -64% | 16% of 16932 | +98% |
| yes | 4775 | 4769 | -11% | -2% | 4734 | -25% | -13% | 4686 | -28% | -24% | 25% of 4772 | +20106% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 16112 | 16075 | -18% | -48% | 15951 | -32% | -58% | 15664 | -36% | -63% | 17% of 16086 | +98% |
| yes | 5597 | 5592 | -19% | -13% | 5544 | -32% | -45% | 5470 | -36% | -62% | 24% of 5592 | +17183% |
