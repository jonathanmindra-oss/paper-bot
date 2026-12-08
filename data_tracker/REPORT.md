# Coin tracker

Updated 2026-12-08 23:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7385 (each once, at first sight)
- Scam filter: 5419 pass, 1966 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2643 | 2638 | -12% | -1% | 2596 | -19% | -4% | 2503 | -21% | -9% | 14% of 2638 | +35143% |
| soltracker | 3678 | 3663 | -16% | -48% | 3562 | -29% | -59% | 3289 | -39% | -64% | 15% of 3666 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7385 | 7361 | -14% | -16% | 7221 | -25% | -44% | 6860 | -32% | -53% | 18% of 7368 | +12693% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1966 | 1960 | -6% | -3% | 1934 | -32% | -29% | 1854 | -32% | -47% | 21% of 1961 | +47173% |
| pass | 5419 | 5401 | -16% | -23% | 5287 | -23% | -47% | 5006 | -32% | -54% | 17% of 5407 | +75% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4641 | 4624 | -17% | -46% | 4517 | -30% | -58% | 4214 | -39% | -64% | 17% of 4628 | +99% |
| yes | 2744 | 2737 | -8% | -0% | 2704 | -16% | -3% | 2646 | -20% | -7% | 19% of 2740 | +33739% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4728 | 4709 | -14% | -38% | 4611 | -29% | -55% | 4343 | -38% | -61% | 20% of 4716 | +97% |
| yes | 2643 | 2638 | -12% | -1% | 2596 | -19% | -4% | 2503 | -21% | -9% | 14% of 2638 | +35143% |
