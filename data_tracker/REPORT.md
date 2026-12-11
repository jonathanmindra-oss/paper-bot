# Coin tracker

Updated 2026-12-11 13:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 8942 (each once, at first sight)
- Scam filter: 6590 pass, 2352 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3010 | 3008 | -14% | -2% | 2983 | -22% | -7% | 2833 | -24% | -12% | 16% of 3008 | +30594% |
| soltracker | 4894 | 4873 | -17% | -49% | 4800 | -29% | -60% | 4411 | -33% | -64% | 15% of 4876 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 8942 | 8915 | -15% | -25% | 8818 | -26% | -51% | 8293 | -30% | -56% | 18% of 8922 | +10412% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2352 | 2348 | -7% | -6% | 2322 | -34% | -47% | 2203 | -34% | -57% | 22% of 2349 | +39313% |
| pass | 6590 | 6567 | -18% | -32% | 6496 | -24% | -51% | 6090 | -28% | -56% | 16% of 6573 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5960 | 5938 | -18% | -49% | 5862 | -30% | -60% | 5430 | -34% | -64% | 17% of 5942 | +100% |
| yes | 2982 | 2977 | -8% | -1% | 2956 | -18% | -4% | 2863 | -22% | -9% | 20% of 2980 | +30869% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 5906 | 5881 | -15% | -42% | 5809 | -28% | -57% | 5434 | -33% | -62% | 19% of 5888 | +99% |
| yes | 3010 | 3008 | -14% | -2% | 2983 | -22% | -7% | 2833 | -24% | -12% | 16% of 3008 | +30594% |
