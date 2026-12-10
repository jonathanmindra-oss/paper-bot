# Coin tracker

Updated 2026-12-10 06:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 8145 (each once, at first sight)
- Scam filter: 5976 pass, 2169 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2809 | 2804 | -13% | -1% | 2776 | -20% | -5% | 2687 | -24% | -10% | 14% of 2804 | +32870% |
| soltracker | 4283 | 4263 | -17% | -49% | 4158 | -29% | -59% | 3834 | -40% | -64% | 15% of 4266 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 8145 | 8117 | -14% | -20% | 7987 | -25% | -48% | 7578 | -33% | -55% | 18% of 8124 | +11485% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2169 | 2165 | -6% | -4% | 2130 | -32% | -39% | 2027 | -33% | -53% | 22% of 2166 | +42846% |
| pass | 5976 | 5952 | -17% | -27% | 5857 | -23% | -49% | 5551 | -33% | -55% | 16% of 5958 | +77% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5295 | 5273 | -18% | -48% | 5159 | -30% | -59% | 4807 | -40% | -64% | 17% of 5277 | +100% |
| yes | 2850 | 2844 | -8% | -0% | 2828 | -17% | -3% | 2771 | -22% | -8% | 19% of 2847 | +32263% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 14 | +2% | -59% | 0% of 26 | +30% |
| no | 5310 | 5287 | -15% | -41% | 5185 | -28% | -56% | 4877 | -39% | -61% | 19% of 5294 | +98% |
| yes | 2809 | 2804 | -13% | -1% | 2776 | -20% | -5% | 2687 | -24% | -10% | 14% of 2804 | +32870% |
