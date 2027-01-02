# Coin tracker

Updated 2027-01-02 15:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 22106 (each once, at first sight)
- Scam filter: 15104 pass, 7002 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5669 | 5666 | -18% | -13% | 5651 | -32% | -46% | 5534 | -36% | -62% | 24% of 5666 | +16860% |
| soltracker | 15548 | 15512 | -19% | -50% | 15429 | -32% | -59% | 15040 | -37% | -64% | 15% of 15519 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 22106 | 22063 | -18% | -43% | 21965 | -32% | -57% | 21468 | -36% | -63% | 18% of 22074 | +4410% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 7002 | 6989 | -15% | -40% | 6951 | -40% | -60% | 6800 | -43% | -65% | 23% of 6993 | +13202% |
| pass | 15104 | 15074 | -20% | -44% | 15014 | -28% | -56% | 14668 | -33% | -62% | 17% of 15081 | +339% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 17276 | 17238 | -20% | -50% | 17149 | -34% | -60% | 16742 | -38% | -64% | 17% of 17246 | +98% |
| yes | 4830 | 4825 | -11% | -2% | 4816 | -25% | -13% | 4726 | -28% | -25% | 26% of 4828 | +19766% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 35 | 35 | -34% | -46% | 35 | -31% | -59% | 26 | -19% | -58% | 3% of 35 | +47% |
| no | 16402 | 16362 | -18% | -48% | 16279 | -32% | -58% | 15908 | -36% | -63% | 17% of 16373 | +99% |
| yes | 5669 | 5666 | -18% | -13% | 5651 | -32% | -46% | 5534 | -36% | -62% | 24% of 5666 | +16860% |
