# Coin tracker

Updated 2027-01-02 15:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 22107 (each once, at first sight)
- Scam filter: 15105 pass, 7002 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5670 | 5668 | -18% | -13% | 5653 | -32% | -46% | 5536 | -36% | -63% | 24% of 5668 | +16854% |
| soltracker | 15548 | 15523 | -19% | -50% | 15429 | -32% | -59% | 15040 | -37% | -64% | 15% of 15530 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 22107 | 22076 | -18% | -43% | 21967 | -32% | -57% | 21470 | -36% | -63% | 18% of 22087 | +4410% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 7002 | 6991 | -15% | -40% | 6951 | -40% | -60% | 6800 | -43% | -65% | 23% of 6995 | +13202% |
| pass | 15105 | 15085 | -20% | -44% | 15016 | -28% | -56% | 14670 | -33% | -62% | 17% of 15092 | +339% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 17276 | 17250 | -20% | -50% | 17151 | -34% | -60% | 16743 | -38% | -64% | 16% of 17258 | +98% |
| yes | 4831 | 4826 | -11% | -2% | 4816 | -25% | -13% | 4727 | -28% | -25% | 26% of 4829 | +19766% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 35 | 35 | -34% | -46% | 35 | -31% | -59% | 26 | -19% | -58% | 3% of 35 | +47% |
| no | 16402 | 16373 | -18% | -48% | 16279 | -32% | -58% | 15908 | -36% | -63% | 17% of 16384 | +99% |
| yes | 5670 | 5668 | -18% | -13% | 5653 | -32% | -46% | 5536 | -36% | -63% | 24% of 5668 | +16854% |
