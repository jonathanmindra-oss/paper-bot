# Coin tracker

Updated 2027-01-01 10:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 21374 (each once, at first sight)
- Scam filter: 14597 pass, 6777 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5517 | 5515 | -19% | -13% | 5494 | -32% | -44% | 5392 | -36% | -61% | 24% of 5515 | +17339% |
| soltracker | 14958 | 14934 | -19% | -50% | 14872 | -33% | -59% | 14604 | -37% | -64% | 15% of 14941 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 21374 | 21344 | -18% | -44% | 21261 | -32% | -57% | 20894 | -36% | -63% | 19% of 21355 | +4553% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6777 | 6770 | -15% | -40% | 6755 | -40% | -60% | 6636 | -43% | -65% | 23% of 6774 | +13582% |
| pass | 14597 | 14574 | -20% | -44% | 14506 | -29% | -56% | 14258 | -33% | -62% | 17% of 14581 | +347% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16653 | 16627 | -20% | -51% | 16559 | -34% | -60% | 16265 | -38% | -65% | 17% of 16635 | +98% |
| yes | 4721 | 4717 | -12% | -2% | 4702 | -25% | -13% | 4629 | -28% | -24% | 25% of 4720 | +20243% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15831 | 15803 | -18% | -48% | 15741 | -32% | -58% | 15476 | -36% | -63% | 17% of 15814 | +98% |
| yes | 5517 | 5515 | -19% | -13% | 5494 | -32% | -44% | 5392 | -36% | -61% | 24% of 5515 | +17339% |
