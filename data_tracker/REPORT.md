# Coin tracker

Updated 2027-01-02 07:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 21943 (each once, at first sight)
- Scam filter: 15002 pass, 6941 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5644 | 5642 | -18% | -13% | 5620 | -32% | -46% | 5511 | -36% | -62% | 24% of 5642 | +16952% |
| soltracker | 15410 | 15382 | -19% | -50% | 15288 | -33% | -59% | 14913 | -37% | -64% | 15% of 15389 | +100% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 21943 | 21909 | -18% | -43% | 21796 | -32% | -57% | 21319 | -36% | -63% | 19% of 21920 | +4443% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6941 | 6927 | -15% | -40% | 6886 | -40% | -60% | 6765 | -43% | -65% | 23% of 6931 | +13325% |
| pass | 15002 | 14982 | -20% | -44% | 14910 | -29% | -56% | 14554 | -33% | -62% | 17% of 14989 | +340% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 17129 | 17100 | -20% | -50% | 17005 | -34% | -60% | 16607 | -38% | -64% | 17% of 17108 | +98% |
| yes | 4814 | 4809 | -11% | -2% | 4791 | -25% | -13% | 4712 | -28% | -25% | 26% of 4812 | +19869% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 35 | 35 | -34% | -46% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 35 | +30% |
| no | 16264 | 16232 | -18% | -48% | 16150 | -32% | -58% | 15782 | -36% | -63% | 17% of 16243 | +98% |
| yes | 5644 | 5642 | -18% | -13% | 5620 | -32% | -46% | 5511 | -36% | -62% | 24% of 5642 | +16952% |
