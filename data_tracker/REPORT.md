# Coin tracker

Updated 2027-01-02 08:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 21959 (each once, at first sight)
- Scam filter: 15012 pass, 6947 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5648 | 5644 | -18% | -13% | 5622 | -32% | -46% | 5511 | -36% | -62% | 24% of 5644 | +16946% |
| soltracker | 15422 | 15393 | -19% | -50% | 15300 | -33% | -59% | 14921 | -37% | -64% | 15% of 15400 | +100% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 21959 | 21922 | -18% | -43% | 21810 | -32% | -57% | 21327 | -36% | -63% | 19% of 21933 | +4440% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6947 | 6933 | -15% | -40% | 6892 | -40% | -60% | 6767 | -43% | -65% | 23% of 6937 | +13313% |
| pass | 15012 | 14989 | -20% | -44% | 14918 | -28% | -56% | 14560 | -33% | -62% | 17% of 14996 | +340% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 17141 | 17111 | -20% | -50% | 17017 | -34% | -60% | 16614 | -38% | -64% | 17% of 17119 | +97% |
| yes | 4818 | 4811 | -11% | -2% | 4793 | -25% | -13% | 4713 | -28% | -25% | 26% of 4814 | +19861% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 35 | 35 | -34% | -46% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 35 | +30% |
| no | 16276 | 16243 | -18% | -48% | 16162 | -32% | -58% | 15790 | -36% | -63% | 17% of 16254 | +98% |
| yes | 5648 | 5644 | -18% | -13% | 5622 | -32% | -46% | 5511 | -36% | -62% | 24% of 5644 | +16946% |
