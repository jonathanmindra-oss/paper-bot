# Coin tracker

Updated 2026-12-10 07:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 8156 (each once, at first sight)
- Scam filter: 5984 pass, 2172 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2812 | 2808 | -13% | -1% | 2783 | -20% | -5% | 2690 | -24% | -10% | 14% of 2808 | +32788% |
| soltracker | 4291 | 4269 | -17% | -49% | 4170 | -29% | -60% | 3847 | -40% | -64% | 15% of 4272 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 8156 | 8127 | -14% | -20% | 8006 | -25% | -48% | 7594 | -33% | -55% | 18% of 8134 | +11459% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2172 | 2166 | -6% | -4% | 2136 | -32% | -39% | 2031 | -33% | -53% | 22% of 2167 | +42726% |
| pass | 5984 | 5961 | -17% | -27% | 5870 | -23% | -49% | 5563 | -33% | -55% | 16% of 5967 | +77% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5305 | 5280 | -18% | -48% | 5172 | -30% | -59% | 4821 | -40% | -64% | 17% of 5284 | +101% |
| yes | 2851 | 2847 | -8% | -0% | 2834 | -18% | -3% | 2773 | -22% | -8% | 19% of 2850 | +32195% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 14 | +2% | -59% | 0% of 26 | +30% |
| no | 5318 | 5293 | -15% | -41% | 5197 | -28% | -56% | 4890 | -39% | -61% | 19% of 5300 | +98% |
| yes | 2812 | 2808 | -13% | -1% | 2783 | -20% | -5% | 2690 | -24% | -10% | 14% of 2808 | +32788% |
