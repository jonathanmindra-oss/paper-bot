# Coin tracker

Updated 2026-12-10 06:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 8147 (each once, at first sight)
- Scam filter: 5977 pass, 2170 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2811 | 2806 | -13% | -1% | 2779 | -20% | -5% | 2689 | -24% | -10% | 15% of 2806 | +32835% |
| soltracker | 4283 | 4269 | -17% | -49% | 4158 | -29% | -59% | 3842 | -40% | -64% | 15% of 4272 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 8147 | 8125 | -14% | -20% | 7990 | -25% | -48% | 7588 | -33% | -55% | 18% of 8132 | +11481% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2170 | 2166 | -6% | -4% | 2133 | -32% | -39% | 2030 | -33% | -53% | 22% of 2167 | +42786% |
| pass | 5977 | 5959 | -17% | -27% | 5857 | -23% | -49% | 5558 | -33% | -55% | 16% of 5965 | +77% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5296 | 5280 | -18% | -48% | 5159 | -30% | -59% | 4816 | -40% | -64% | 17% of 5284 | +100% |
| yes | 2851 | 2845 | -8% | -1% | 2831 | -17% | -3% | 2772 | -22% | -8% | 19% of 2848 | +32229% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 14 | +2% | -59% | 0% of 26 | +30% |
| no | 5310 | 5293 | -15% | -41% | 5185 | -28% | -56% | 4885 | -39% | -61% | 19% of 5300 | +98% |
| yes | 2811 | 2806 | -13% | -1% | 2779 | -20% | -5% | 2689 | -24% | -10% | 15% of 2806 | +32835% |
