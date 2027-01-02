# Coin tracker

Updated 2027-01-02 10:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 21983 (each once, at first sight)
- Scam filter: 15026 pass, 6957 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5654 | 5650 | -18% | -13% | 5632 | -32% | -46% | 5515 | -36% | -62% | 24% of 5650 | +16916% |
| soltracker | 15440 | 15423 | -19% | -50% | 15338 | -32% | -59% | 14949 | -37% | -64% | 15% of 15430 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 21983 | 21958 | -18% | -43% | 21857 | -32% | -57% | 21359 | -36% | -63% | 19% of 21969 | +4431% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6957 | 6949 | -15% | -40% | 6906 | -40% | -60% | 6774 | -43% | -65% | 23% of 6953 | +13287% |
| pass | 15026 | 15009 | -20% | -44% | 14951 | -28% | -56% | 14585 | -33% | -62% | 17% of 15016 | +340% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 17163 | 17142 | -20% | -50% | 17057 | -34% | -60% | 16642 | -38% | -64% | 17% of 17150 | +98% |
| yes | 4820 | 4816 | -11% | -2% | 4800 | -25% | -13% | 4717 | -28% | -25% | 26% of 4819 | +19832% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 35 | 35 | -34% | -46% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 35 | +30% |
| no | 16294 | 16273 | -18% | -48% | 16199 | -32% | -58% | 15818 | -36% | -63% | 17% of 16284 | +99% |
| yes | 5654 | 5650 | -18% | -13% | 5632 | -32% | -46% | 5515 | -36% | -62% | 24% of 5650 | +16916% |
