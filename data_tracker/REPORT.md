# Coin tracker

Updated 2026-12-11 18:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 9073 (each once, at first sight)
- Scam filter: 6683 pass, 2390 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3036 | 3034 | -14% | -2% | 3008 | -22% | -7% | 2879 | -25% | -12% | 16% of 3034 | +30340% |
| soltracker | 4999 | 4971 | -16% | -49% | 4874 | -29% | -60% | 4529 | -33% | -64% | 15% of 4974 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 9073 | 9039 | -15% | -25% | 8916 | -26% | -51% | 8453 | -30% | -57% | 18% of 9046 | +10299% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2390 | 2382 | -7% | -6% | 2348 | -33% | -48% | 2238 | -35% | -57% | 22% of 2383 | +38879% |
| pass | 6683 | 6657 | -17% | -32% | 6568 | -24% | -51% | 6215 | -29% | -57% | 16% of 6663 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6076 | 6046 | -18% | -48% | 5939 | -30% | -60% | 5559 | -34% | -65% | 17% of 6050 | +101% |
| yes | 2997 | 2993 | -8% | -1% | 2977 | -18% | -4% | 2894 | -22% | -9% | 20% of 2996 | +30652% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6011 | 5979 | -15% | -42% | 5882 | -28% | -57% | 5548 | -33% | -62% | 19% of 5986 | +99% |
| yes | 3036 | 3034 | -14% | -2% | 3008 | -22% | -7% | 2879 | -25% | -12% | 16% of 3034 | +30340% |
