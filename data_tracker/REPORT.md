# Coin tracker

Updated 2027-01-02 13:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 22058 (each once, at first sight)
- Scam filter: 15069 pass, 6989 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5663 | 5659 | -18% | -13% | 5644 | -32% | -46% | 5522 | -36% | -62% | 24% of 5659 | +16881% |
| soltracker | 15506 | 15480 | -19% | -50% | 15395 | -32% | -59% | 14997 | -37% | -64% | 15% of 15487 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 22058 | 22024 | -18% | -43% | 21924 | -32% | -57% | 21414 | -36% | -63% | 18% of 22035 | +4418% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6989 | 6975 | -15% | -40% | 6933 | -40% | -60% | 6785 | -43% | -65% | 23% of 6979 | +13236% |
| pass | 15069 | 15049 | -19% | -44% | 14991 | -28% | -56% | 14629 | -33% | -62% | 17% of 15056 | +340% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 17232 | 17203 | -20% | -50% | 17113 | -34% | -60% | 16693 | -38% | -64% | 17% of 17211 | +99% |
| yes | 4826 | 4821 | -11% | -2% | 4811 | -25% | -13% | 4721 | -28% | -25% | 26% of 4824 | +19787% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 35 | 35 | -34% | -46% | 35 | -31% | -59% | 26 | -19% | -58% | 3% of 35 | +47% |
| no | 16360 | 16330 | -18% | -48% | 16245 | -32% | -58% | 15866 | -36% | -63% | 17% of 16341 | +99% |
| yes | 5663 | 5659 | -18% | -13% | 5644 | -32% | -46% | 5522 | -36% | -62% | 24% of 5659 | +16881% |
