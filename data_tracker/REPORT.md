# Coin tracker

Updated 2026-12-12 06:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 9362 (each once, at first sight)
- Scam filter: 6904 pass, 2458 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3112 | 3106 | -14% | -2% | 3083 | -22% | -8% | 2980 | -26% | -14% | 16% of 3106 | +29604% |
| soltracker | 5216 | 5195 | -17% | -49% | 5104 | -30% | -60% | 4785 | -34% | -64% | 15% of 5198 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 9362 | 9331 | -15% | -26% | 9218 | -27% | -51% | 8800 | -31% | -58% | 18% of 9338 | +9965% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2458 | 2450 | -7% | -6% | 2425 | -34% | -50% | 2316 | -35% | -58% | 23% of 2451 | +37650% |
| pass | 6904 | 6881 | -18% | -33% | 6793 | -24% | -52% | 6484 | -30% | -57% | 16% of 6887 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6308 | 6284 | -18% | -49% | 6188 | -31% | -60% | 5846 | -35% | -65% | 17% of 6288 | +101% |
| yes | 3054 | 3047 | -8% | -1% | 3030 | -18% | -4% | 2954 | -23% | -9% | 20% of 3050 | +30117% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6224 | 6199 | -15% | -43% | 6109 | -29% | -57% | 5794 | -34% | -62% | 19% of 6206 | +99% |
| yes | 3112 | 3106 | -14% | -2% | 3083 | -22% | -8% | 2980 | -26% | -14% | 16% of 3106 | +29604% |
