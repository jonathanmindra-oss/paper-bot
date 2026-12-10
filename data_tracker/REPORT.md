# Coin tracker

Updated 2026-12-10 09:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 8206 (each once, at first sight)
- Scam filter: 6024 pass, 2182 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2822 | 2817 | -13% | -1% | 2798 | -20% | -6% | 2695 | -24% | -10% | 15% of 2817 | +32612% |
| soltracker | 4331 | 4311 | -17% | -49% | 4218 | -29% | -59% | 3874 | -40% | -64% | 15% of 4314 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 8206 | 8177 | -14% | -20% | 8067 | -25% | -48% | 7626 | -33% | -55% | 18% of 8184 | +11372% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2182 | 2177 | -6% | -4% | 2151 | -32% | -39% | 2042 | -33% | -53% | 22% of 2178 | +42429% |
| pass | 6024 | 6000 | -17% | -28% | 5916 | -23% | -50% | 5584 | -34% | -55% | 16% of 6006 | +77% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5347 | 5325 | -18% | -48% | 5226 | -30% | -59% | 4849 | -40% | -64% | 17% of 5329 | +100% |
| yes | 2859 | 2852 | -8% | -0% | 2841 | -18% | -3% | 2777 | -22% | -8% | 19% of 2855 | +32115% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 14 | +2% | -59% | 0% of 26 | +30% |
| no | 5358 | 5334 | -15% | -41% | 5243 | -28% | -56% | 4917 | -39% | -61% | 19% of 5341 | +98% |
| yes | 2822 | 2817 | -13% | -1% | 2798 | -20% | -6% | 2695 | -24% | -10% | 15% of 2817 | +32612% |
