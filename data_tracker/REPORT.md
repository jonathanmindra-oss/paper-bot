# Coin tracker

Updated 2026-12-12 04:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 9298 (each once, at first sight)
- Scam filter: 6854 pass, 2444 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3102 | 3097 | -14% | -2% | 3062 | -22% | -8% | 2966 | -26% | -14% | 16% of 3097 | +29807% |
| soltracker | 5162 | 5149 | -17% | -49% | 5050 | -30% | -60% | 4747 | -34% | -64% | 15% of 5152 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 9298 | 9276 | -15% | -26% | 9144 | -27% | -51% | 8750 | -31% | -57% | 18% of 9283 | +10045% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2444 | 2436 | -7% | -6% | 2405 | -34% | -50% | 2299 | -35% | -58% | 23% of 2437 | +37962% |
| pass | 6854 | 6840 | -18% | -33% | 6739 | -24% | -51% | 6451 | -30% | -57% | 16% of 6846 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6252 | 6238 | -18% | -49% | 6130 | -31% | -60% | 5804 | -35% | -65% | 17% of 6242 | +101% |
| yes | 3046 | 3038 | -8% | -1% | 3014 | -18% | -4% | 2946 | -23% | -9% | 20% of 3041 | +30277% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6170 | 6153 | -15% | -43% | 6056 | -29% | -57% | 5758 | -34% | -62% | 19% of 6160 | +99% |
| yes | 3102 | 3097 | -14% | -2% | 3062 | -22% | -8% | 2966 | -26% | -14% | 16% of 3097 | +29807% |
