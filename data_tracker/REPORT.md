# Coin tracker

Updated 2026-12-10 23:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 8620 (each once, at first sight)
- Scam filter: 6344 pass, 2276 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2922 | 2913 | -13% | -1% | 2864 | -20% | -6% | 2772 | -24% | -11% | 15% of 2913 | +31863% |
| soltracker | 4653 | 4629 | -16% | -49% | 4493 | -29% | -60% | 4134 | -32% | -64% | 15% of 4632 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 8620 | 8584 | -14% | -23% | 8402 | -26% | -50% | 7959 | -29% | -55% | 18% of 8591 | +10923% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2276 | 2268 | -7% | -5% | 2228 | -33% | -41% | 2124 | -34% | -55% | 22% of 2269 | +40967% |
| pass | 6344 | 6316 | -17% | -30% | 6174 | -23% | -50% | 5835 | -28% | -56% | 16% of 6322 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5696 | 5669 | -18% | -48% | 5520 | -30% | -60% | 5132 | -33% | -64% | 17% of 5673 | +100% |
| yes | 2924 | 2915 | -8% | -1% | 2882 | -17% | -3% | 2827 | -22% | -8% | 20% of 2918 | +31660% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 5672 | 5645 | -15% | -42% | 5512 | -29% | -57% | 5161 | -32% | -61% | 19% of 5652 | +98% |
| yes | 2922 | 2913 | -13% | -1% | 2864 | -20% | -6% | 2772 | -24% | -11% | 15% of 2913 | +31863% |
