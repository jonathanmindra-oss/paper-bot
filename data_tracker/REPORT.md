# Coin tracker

Updated 2026-12-11 17:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 9033 (each once, at first sight)
- Scam filter: 6654 pass, 2379 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3030 | 3024 | -14% | -2% | 3004 | -22% | -7% | 2860 | -25% | -12% | 16% of 3024 | +30381% |
| soltracker | 4965 | 4932 | -17% | -49% | 4851 | -29% | -60% | 4482 | -33% | -64% | 15% of 4935 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 9033 | 8990 | -15% | -25% | 8889 | -26% | -51% | 8388 | -30% | -57% | 18% of 8997 | +10330% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2379 | 2368 | -7% | -6% | 2341 | -34% | -47% | 2225 | -34% | -57% | 22% of 2369 | +38995% |
| pass | 6654 | 6622 | -17% | -32% | 6548 | -24% | -51% | 6163 | -29% | -57% | 16% of 6628 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6040 | 6004 | -18% | -49% | 5915 | -30% | -60% | 5508 | -34% | -64% | 17% of 6008 | +101% |
| yes | 2993 | 2986 | -8% | -1% | 2974 | -18% | -4% | 2880 | -22% | -9% | 20% of 2989 | +30683% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 5977 | 5940 | -15% | -42% | 5859 | -28% | -57% | 5502 | -33% | -62% | 19% of 5947 | +99% |
| yes | 3030 | 3024 | -14% | -2% | 3004 | -22% | -7% | 2860 | -25% | -12% | 16% of 3024 | +30381% |
