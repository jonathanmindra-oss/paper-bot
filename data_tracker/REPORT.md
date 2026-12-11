# Coin tracker

Updated 2026-12-11 16:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 9020 (each once, at first sight)
- Scam filter: 6642 pass, 2378 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3028 | 3024 | -14% | -2% | 3003 | -22% | -7% | 2859 | -25% | -12% | 16% of 3024 | +30391% |
| soltracker | 4954 | 4924 | -16% | -49% | 4846 | -29% | -60% | 4482 | -33% | -64% | 15% of 4927 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 9020 | 8982 | -15% | -25% | 8883 | -26% | -51% | 8387 | -30% | -57% | 18% of 8989 | +10337% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2378 | 2366 | -7% | -6% | 2340 | -34% | -47% | 2224 | -34% | -57% | 22% of 2367 | +39012% |
| pass | 6642 | 6616 | -17% | -32% | 6543 | -24% | -51% | 6163 | -29% | -57% | 16% of 6622 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6028 | 5996 | -18% | -49% | 5909 | -30% | -60% | 5508 | -34% | -64% | 17% of 6000 | +101% |
| yes | 2992 | 2986 | -8% | -1% | 2974 | -18% | -4% | 2879 | -22% | -9% | 20% of 2989 | +30683% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 5966 | 5932 | -15% | -42% | 5854 | -28% | -57% | 5502 | -33% | -62% | 19% of 5939 | +99% |
| yes | 3028 | 3024 | -14% | -2% | 3003 | -22% | -7% | 2859 | -25% | -12% | 16% of 3024 | +30391% |
