# Coin tracker

Updated 2027-01-02 16:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 22147 (each once, at first sight)
- Scam filter: 15134 pass, 7013 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5675 | 5670 | -18% | -13% | 5655 | -32% | -46% | 5540 | -36% | -63% | 24% of 5670 | +16848% |
| soltracker | 15583 | 15541 | -19% | -50% | 15439 | -32% | -59% | 15072 | -37% | -63% | 15% of 15548 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 22147 | 22096 | -18% | -43% | 21979 | -32% | -57% | 21506 | -36% | -63% | 18% of 22107 | +4407% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 7013 | 6998 | -15% | -40% | 6953 | -40% | -60% | 6806 | -43% | -65% | 23% of 7002 | +13198% |
| pass | 15134 | 15098 | -20% | -44% | 15026 | -28% | -56% | 14700 | -33% | -62% | 17% of 15105 | +339% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 17313 | 17268 | -20% | -50% | 17161 | -34% | -60% | 16775 | -38% | -64% | 16% of 17276 | +98% |
| yes | 4834 | 4828 | -11% | -2% | 4818 | -25% | -13% | 4731 | -28% | -25% | 26% of 4831 | +19758% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 35 | 35 | -34% | -46% | 35 | -31% | -59% | 26 | -19% | -58% | 3% of 35 | +47% |
| no | 16437 | 16391 | -18% | -48% | 16289 | -32% | -58% | 15940 | -36% | -63% | 17% of 16402 | +99% |
| yes | 5675 | 5670 | -18% | -13% | 5655 | -32% | -46% | 5540 | -36% | -63% | 24% of 5670 | +16848% |
