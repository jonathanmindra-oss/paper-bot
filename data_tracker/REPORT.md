# Coin tracker

Updated 2026-12-11 09:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 8860 (each once, at first sight)
- Scam filter: 6527 pass, 2333 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2994 | 2986 | -14% | -2% | 2963 | -22% | -7% | 2822 | -24% | -12% | 16% of 2986 | +30800% |
| soltracker | 4828 | 4808 | -17% | -49% | 4728 | -29% | -60% | 4329 | -32% | -64% | 15% of 4811 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 8860 | 8828 | -15% | -25% | 8728 | -26% | -51% | 8200 | -30% | -56% | 18% of 8835 | +10518% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2333 | 2324 | -7% | -6% | 2294 | -34% | -46% | 2181 | -34% | -56% | 22% of 2325 | +39791% |
| pass | 6527 | 6504 | -18% | -31% | 6434 | -24% | -51% | 6019 | -28% | -56% | 16% of 6510 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5891 | 5870 | -18% | -48% | 5782 | -30% | -60% | 5344 | -34% | -64% | 17% of 5874 | +100% |
| yes | 2969 | 2958 | -8% | -1% | 2946 | -18% | -4% | 2856 | -22% | -9% | 20% of 2961 | +30973% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 5840 | 5816 | -15% | -42% | 5739 | -28% | -57% | 5352 | -32% | -62% | 19% of 5823 | +99% |
| yes | 2994 | 2986 | -14% | -2% | 2963 | -22% | -7% | 2822 | -24% | -12% | 16% of 2986 | +30800% |
