# Coin tracker

Updated 2026-12-10 08:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 8183 (each once, at first sight)
- Scam filter: 6005 pass, 2178 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2816 | 2811 | -13% | -1% | 2789 | -20% | -5% | 2691 | -24% | -10% | 15% of 2811 | +32717% |
| soltracker | 4314 | 4288 | -17% | -49% | 4193 | -29% | -59% | 3850 | -40% | -64% | 15% of 4291 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 8183 | 8148 | -14% | -20% | 8034 | -25% | -48% | 7598 | -33% | -55% | 18% of 8155 | +11419% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2178 | 2171 | -6% | -4% | 2144 | -32% | -39% | 2033 | -33% | -53% | 22% of 2172 | +42567% |
| pass | 6005 | 5977 | -17% | -28% | 5890 | -23% | -49% | 5565 | -33% | -55% | 16% of 5983 | +77% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5329 | 5300 | -18% | -48% | 5196 | -30% | -59% | 4824 | -40% | -64% | 17% of 5304 | +100% |
| yes | 2854 | 2848 | -8% | -0% | 2838 | -18% | -3% | 2774 | -22% | -8% | 19% of 2851 | +32149% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 14 | +2% | -59% | 0% of 26 | +30% |
| no | 5341 | 5311 | -15% | -41% | 5219 | -28% | -56% | 4893 | -39% | -61% | 19% of 5318 | +98% |
| yes | 2816 | 2811 | -13% | -1% | 2789 | -20% | -5% | 2691 | -24% | -10% | 15% of 2811 | +32717% |
