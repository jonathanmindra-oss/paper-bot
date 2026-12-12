# Coin tracker

Updated 2026-12-12 04:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 9307 (each once, at first sight)
- Scam filter: 6863 pass, 2444 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3103 | 3097 | -14% | -2% | 3065 | -22% | -8% | 2967 | -26% | -14% | 16% of 3097 | +29778% |
| soltracker | 5170 | 5149 | -17% | -49% | 5065 | -30% | -60% | 4747 | -34% | -64% | 15% of 5152 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 9307 | 9276 | -15% | -26% | 9161 | -27% | -51% | 8751 | -31% | -57% | 18% of 9283 | +10026% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2444 | 2436 | -7% | -6% | 2408 | -34% | -50% | 2299 | -35% | -58% | 23% of 2437 | +37915% |
| pass | 6863 | 6840 | -18% | -33% | 6753 | -24% | -52% | 6452 | -30% | -57% | 16% of 6846 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6260 | 6238 | -18% | -49% | 6145 | -31% | -60% | 5805 | -35% | -65% | 17% of 6242 | +100% |
| yes | 3047 | 3038 | -8% | -1% | 3016 | -18% | -4% | 2946 | -23% | -9% | 20% of 3041 | +30257% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6178 | 6153 | -15% | -43% | 6070 | -29% | -57% | 5758 | -34% | -62% | 19% of 6160 | +99% |
| yes | 3103 | 3097 | -14% | -2% | 3065 | -22% | -8% | 2967 | -26% | -14% | 16% of 3097 | +29778% |
