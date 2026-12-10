# Coin tracker

Updated 2026-12-10 07:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 8166 (each once, at first sight)
- Scam filter: 5991 pass, 2175 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2812 | 2811 | -13% | -1% | 2784 | -20% | -5% | 2690 | -24% | -10% | 14% of 2811 | +32776% |
| soltracker | 4301 | 4280 | -17% | -49% | 4179 | -29% | -59% | 3847 | -40% | -64% | 15% of 4283 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 8166 | 8140 | -14% | -20% | 8016 | -25% | -48% | 7594 | -33% | -55% | 18% of 8147 | +11444% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2175 | 2169 | -6% | -4% | 2138 | -32% | -39% | 2031 | -33% | -53% | 22% of 2170 | +42686% |
| pass | 5991 | 5971 | -17% | -28% | 5878 | -23% | -49% | 5563 | -33% | -55% | 16% of 5977 | +77% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5315 | 5292 | -18% | -48% | 5181 | -30% | -59% | 4821 | -40% | -64% | 17% of 5296 | +101% |
| yes | 2851 | 2848 | -8% | -0% | 2835 | -18% | -3% | 2773 | -22% | -8% | 19% of 2851 | +32183% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 14 | +2% | -59% | 0% of 26 | +30% |
| no | 5328 | 5303 | -15% | -41% | 5206 | -28% | -56% | 4890 | -39% | -61% | 19% of 5310 | +98% |
| yes | 2812 | 2811 | -13% | -1% | 2784 | -20% | -5% | 2690 | -24% | -10% | 14% of 2811 | +32776% |
