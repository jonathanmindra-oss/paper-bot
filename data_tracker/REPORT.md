# Coin tracker

Updated 2027-01-02 11:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 22014 (each once, at first sight)
- Scam filter: 15045 pass, 6969 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5657 | 5655 | -18% | -13% | 5635 | -32% | -46% | 5518 | -36% | -62% | 24% of 5655 | +16907% |
| soltracker | 15468 | 15437 | -19% | -50% | 15358 | -32% | -59% | 14960 | -37% | -64% | 15% of 15444 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 22014 | 21977 | -18% | -43% | 21879 | -32% | -57% | 21373 | -36% | -63% | 19% of 21988 | +4427% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6969 | 6953 | -15% | -40% | 6914 | -40% | -60% | 6778 | -43% | -65% | 23% of 6957 | +13272% |
| pass | 15045 | 15024 | -20% | -44% | 14965 | -28% | -56% | 14595 | -33% | -62% | 17% of 15031 | +340% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 17192 | 17159 | -20% | -50% | 17076 | -34% | -60% | 16654 | -38% | -64% | 17% of 17167 | +98% |
| yes | 4822 | 4818 | -11% | -2% | 4803 | -25% | -13% | 4719 | -28% | -25% | 26% of 4821 | +19820% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 35 | 35 | -34% | -46% | 26 | -33% | -57% | 26 | -19% | -58% | 3% of 35 | +30% |
| no | 16322 | 16287 | -18% | -48% | 16218 | -32% | -58% | 15829 | -36% | -63% | 17% of 16298 | +99% |
| yes | 5657 | 5655 | -18% | -13% | 5635 | -32% | -46% | 5518 | -36% | -62% | 24% of 5655 | +16907% |
