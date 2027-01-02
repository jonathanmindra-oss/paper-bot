# Coin tracker

Updated 2027-01-02 18:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 22196 (each once, at first sight)
- Scam filter: 15163 pass, 7033 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5688 | 5678 | -18% | -13% | 5658 | -32% | -46% | 5553 | -36% | -63% | 24% of 5678 | +16839% |
| soltracker | 15619 | 15595 | -19% | -50% | 15474 | -32% | -59% | 15114 | -37% | -63% | 15% of 15602 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 22196 | 22158 | -18% | -43% | 22017 | -32% | -57% | 21561 | -36% | -63% | 19% of 22169 | +4400% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 7033 | 7019 | -15% | -40% | 6970 | -40% | -60% | 6819 | -43% | -65% | 23% of 7023 | +13166% |
| pass | 15163 | 15139 | -20% | -44% | 15047 | -28% | -56% | 14742 | -33% | -62% | 17% of 15146 | +339% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 17353 | 17324 | -20% | -50% | 17197 | -34% | -60% | 16820 | -38% | -64% | 17% of 17332 | +98% |
| yes | 4843 | 4834 | -11% | -2% | 4820 | -25% | -13% | 4741 | -28% | -25% | 26% of 4837 | +19750% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 35 | 35 | -34% | -46% | 35 | -31% | -59% | 26 | -19% | -58% | 3% of 35 | +47% |
| no | 16473 | 16445 | -18% | -48% | 16324 | -32% | -58% | 15982 | -36% | -63% | 17% of 16456 | +99% |
| yes | 5688 | 5678 | -18% | -13% | 5658 | -32% | -46% | 5553 | -36% | -63% | 24% of 5678 | +16839% |
