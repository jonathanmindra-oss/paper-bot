# Coin tracker

Updated 2026-12-11 18:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 9060 (each once, at first sight)
- Scam filter: 6672 pass, 2388 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3036 | 3032 | -14% | -2% | 3007 | -22% | -7% | 2877 | -25% | -12% | 16% of 3032 | +30351% |
| soltracker | 4986 | 4962 | -17% | -49% | 4874 | -29% | -60% | 4529 | -33% | -64% | 15% of 4965 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 9060 | 9028 | -15% | -25% | 8915 | -26% | -51% | 8451 | -30% | -57% | 18% of 9035 | +10300% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2388 | 2379 | -7% | -6% | 2348 | -33% | -48% | 2238 | -35% | -57% | 22% of 2380 | +38879% |
| pass | 6672 | 6649 | -17% | -32% | 6567 | -24% | -51% | 6213 | -29% | -57% | 16% of 6655 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6063 | 6037 | -18% | -48% | 5939 | -30% | -60% | 5559 | -34% | -65% | 17% of 6041 | +101% |
| yes | 2997 | 2991 | -8% | -1% | 2976 | -18% | -4% | 2892 | -22% | -9% | 20% of 2994 | +30662% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 5998 | 5970 | -15% | -42% | 5882 | -28% | -57% | 5548 | -33% | -62% | 19% of 5977 | +99% |
| yes | 3036 | 3032 | -14% | -2% | 3007 | -22% | -7% | 2877 | -25% | -12% | 16% of 3032 | +30351% |
