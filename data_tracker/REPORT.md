# Coin tracker

Updated 2026-12-10 05:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 8125 (each once, at first sight)
- Scam filter: 5959 pass, 2166 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2805 | 2801 | -13% | -1% | 2772 | -20% | -5% | 2682 | -24% | -10% | 14% of 2801 | +32918% |
| soltracker | 4266 | 4244 | -17% | -49% | 4134 | -29% | -59% | 3812 | -41% | -64% | 15% of 4247 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 8125 | 8095 | -14% | -20% | 7959 | -26% | -48% | 7551 | -34% | -55% | 18% of 8102 | +11525% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2166 | 2160 | -6% | -4% | 2124 | -32% | -39% | 2019 | -34% | -52% | 22% of 2161 | +42967% |
| pass | 5959 | 5935 | -17% | -27% | 5835 | -23% | -49% | 5532 | -33% | -55% | 16% of 5941 | +77% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5278 | 5253 | -18% | -48% | 5132 | -30% | -59% | 4784 | -41% | -64% | 17% of 5257 | +100% |
| yes | 2847 | 2842 | -8% | -0% | 2827 | -18% | -3% | 2767 | -22% | -8% | 19% of 2845 | +32274% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 14 | +2% | -59% | 0% of 26 | +30% |
| no | 5294 | 5268 | -15% | -41% | 5161 | -29% | -56% | 4855 | -39% | -61% | 19% of 5275 | +98% |
| yes | 2805 | 2801 | -13% | -1% | 2772 | -20% | -5% | 2682 | -24% | -10% | 14% of 2801 | +32918% |
