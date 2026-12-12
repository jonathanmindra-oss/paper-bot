# Coin tracker

Updated 2026-12-12 03:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 9297 (each once, at first sight)
- Scam filter: 6853 pass, 2444 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3101 | 3095 | -14% | -2% | 3060 | -22% | -8% | 2964 | -26% | -14% | 16% of 3095 | +29826% |
| soltracker | 5162 | 5142 | -17% | -49% | 5050 | -30% | -60% | 4737 | -34% | -64% | 15% of 5145 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 9297 | 9268 | -15% | -26% | 9142 | -27% | -51% | 8738 | -31% | -57% | 18% of 9275 | +10047% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2444 | 2435 | -7% | -6% | 2404 | -34% | -50% | 2297 | -35% | -58% | 23% of 2436 | +37978% |
| pass | 6853 | 6833 | -18% | -33% | 6738 | -24% | -51% | 6441 | -30% | -57% | 16% of 6839 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6252 | 6230 | -18% | -49% | 6130 | -31% | -60% | 5792 | -35% | -65% | 17% of 6234 | +101% |
| yes | 3045 | 3038 | -8% | -1% | 3012 | -18% | -4% | 2946 | -23% | -9% | 20% of 3041 | +30297% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6170 | 6147 | -15% | -43% | 6056 | -29% | -57% | 5748 | -33% | -62% | 19% of 6154 | +99% |
| yes | 3101 | 3095 | -14% | -2% | 3060 | -22% | -8% | 2964 | -26% | -14% | 16% of 3095 | +29826% |
