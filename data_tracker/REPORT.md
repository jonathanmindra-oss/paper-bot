# Coin tracker

Updated 2026-12-11 11:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 8896 (each once, at first sight)
- Scam filter: 6554 pass, 2342 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3005 | 3001 | -14% | -2% | 2975 | -22% | -7% | 2827 | -24% | -12% | 15% of 3001 | +30676% |
| soltracker | 4853 | 4839 | -17% | -49% | 4769 | -29% | -60% | 4354 | -32% | -64% | 15% of 4842 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 8896 | 8874 | -15% | -25% | 8780 | -26% | -51% | 8230 | -30% | -56% | 18% of 8881 | +10457% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2342 | 2338 | -7% | -6% | 2310 | -34% | -47% | 2186 | -34% | -56% | 22% of 2339 | +39516% |
| pass | 6554 | 6536 | -17% | -31% | 6470 | -23% | -51% | 6044 | -28% | -56% | 16% of 6542 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5919 | 5902 | -18% | -48% | 5830 | -30% | -60% | 5371 | -34% | -64% | 17% of 5906 | +100% |
| yes | 2977 | 2972 | -8% | -1% | 2950 | -18% | -4% | 2859 | -22% | -9% | 20% of 2975 | +30931% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 5865 | 5847 | -15% | -42% | 5779 | -28% | -57% | 5377 | -32% | -62% | 19% of 5854 | +99% |
| yes | 3005 | 3001 | -14% | -2% | 2975 | -22% | -7% | 2827 | -24% | -12% | 15% of 3001 | +30676% |
