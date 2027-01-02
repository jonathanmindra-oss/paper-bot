# Coin tracker

Updated 2027-01-02 16:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 22125 (each once, at first sight)
- Scam filter: 15119 pass, 7006 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5672 | 5669 | -18% | -13% | 5655 | -32% | -46% | 5538 | -36% | -63% | 24% of 5669 | +16848% |
| soltracker | 15564 | 15541 | -19% | -50% | 15435 | -32% | -59% | 15056 | -37% | -63% | 15% of 15548 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 22125 | 22095 | -18% | -43% | 21975 | -32% | -57% | 21488 | -36% | -63% | 18% of 22106 | +4408% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 7006 | 6998 | -15% | -40% | 6953 | -40% | -60% | 6802 | -43% | -65% | 23% of 7002 | +13198% |
| pass | 15119 | 15097 | -20% | -44% | 15022 | -28% | -56% | 14686 | -33% | -62% | 17% of 15104 | +339% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 17294 | 17268 | -20% | -50% | 17157 | -34% | -60% | 16760 | -38% | -64% | 16% of 17276 | +98% |
| yes | 4831 | 4827 | -11% | -2% | 4818 | -25% | -13% | 4728 | -28% | -25% | 26% of 4830 | +19758% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 35 | 35 | -34% | -46% | 35 | -31% | -59% | 26 | -19% | -58% | 3% of 35 | +47% |
| no | 16418 | 16391 | -18% | -48% | 16285 | -32% | -58% | 15924 | -36% | -63% | 17% of 16402 | +99% |
| yes | 5672 | 5669 | -18% | -13% | 5655 | -32% | -46% | 5538 | -36% | -63% | 24% of 5669 | +16848% |
