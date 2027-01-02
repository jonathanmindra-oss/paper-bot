# Coin tracker

Updated 2027-01-02 14:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 22059 (each once, at first sight)
- Scam filter: 15070 pass, 6989 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5664 | 5660 | -18% | -13% | 5645 | -32% | -46% | 5526 | -36% | -62% | 24% of 5660 | +16878% |
| soltracker | 15506 | 15489 | -19% | -50% | 15405 | -32% | -59% | 15001 | -37% | -64% | 15% of 15496 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 22059 | 22034 | -18% | -43% | 21935 | -32% | -57% | 21421 | -36% | -63% | 18% of 22045 | +4416% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6989 | 6980 | -15% | -40% | 6937 | -40% | -60% | 6787 | -43% | -65% | 23% of 6984 | +13228% |
| pass | 15070 | 15054 | -20% | -44% | 14998 | -28% | -56% | 14634 | -33% | -62% | 17% of 15061 | +339% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 17232 | 17213 | -20% | -50% | 17123 | -34% | -60% | 16699 | -38% | -64% | 17% of 17221 | +98% |
| yes | 4827 | 4821 | -11% | -2% | 4812 | -25% | -13% | 4722 | -28% | -25% | 26% of 4824 | +19783% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 35 | 35 | -34% | -46% | 35 | -31% | -59% | 26 | -19% | -58% | 3% of 35 | +47% |
| no | 16360 | 16339 | -18% | -48% | 16255 | -32% | -58% | 15869 | -36% | -63% | 17% of 16350 | +99% |
| yes | 5664 | 5660 | -18% | -13% | 5645 | -32% | -46% | 5526 | -36% | -62% | 24% of 5660 | +16878% |
