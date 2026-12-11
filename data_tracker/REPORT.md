# Coin tracker

Updated 2026-12-11 23:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 9217 (each once, at first sight)
- Scam filter: 6793 pass, 2424 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3079 | 3070 | -14% | -2% | 3032 | -22% | -7% | 2927 | -26% | -13% | 16% of 3070 | +30101% |
| soltracker | 5103 | 5078 | -17% | -49% | 4972 | -29% | -60% | 4661 | -33% | -64% | 15% of 5081 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 9217 | 9179 | -15% | -26% | 9038 | -26% | -51% | 8629 | -31% | -57% | 18% of 9186 | +10162% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2424 | 2411 | -7% | -6% | 2381 | -34% | -49% | 2277 | -35% | -58% | 23% of 2412 | +38344% |
| pass | 6793 | 6768 | -17% | -32% | 6657 | -24% | -51% | 6352 | -29% | -57% | 16% of 6774 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6186 | 6159 | -18% | -49% | 6047 | -31% | -60% | 5705 | -35% | -65% | 17% of 6163 | +101% |
| yes | 3031 | 3020 | -8% | -1% | 2991 | -18% | -4% | 2924 | -23% | -9% | 20% of 3023 | +30509% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6112 | 6083 | -15% | -43% | 5980 | -29% | -57% | 5676 | -33% | -62% | 19% of 6090 | +100% |
| yes | 3079 | 3070 | -14% | -2% | 3032 | -22% | -7% | 2927 | -26% | -13% | 16% of 3070 | +30101% |
