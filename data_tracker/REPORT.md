# Coin tracker

Updated 2026-12-09 01:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7456 (each once, at first sight)
- Scam filter: 5471 pass, 1985 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2659 | 2651 | -12% | -1% | 2614 | -19% | -5% | 2523 | -22% | -9% | 14% of 2651 | +34901% |
| soltracker | 3734 | 3700 | -17% | -48% | 3601 | -29% | -59% | 3323 | -39% | -64% | 15% of 3703 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7456 | 7410 | -14% | -17% | 7277 | -25% | -44% | 6912 | -32% | -53% | 18% of 7417 | +12596% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1985 | 1974 | -7% | -3% | 1946 | -32% | -30% | 1865 | -32% | -47% | 21% of 1975 | +46884% |
| pass | 5471 | 5436 | -16% | -23% | 5331 | -23% | -47% | 5047 | -32% | -54% | 17% of 5442 | +75% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4700 | 4664 | -17% | -47% | 4558 | -30% | -58% | 4252 | -39% | -63% | 17% of 4668 | +99% |
| yes | 2756 | 2746 | -8% | -0% | 2719 | -17% | -3% | 2660 | -21% | -7% | 19% of 2749 | +33553% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4783 | 4745 | -15% | -39% | 4649 | -29% | -55% | 4375 | -38% | -61% | 20% of 4752 | +97% |
| yes | 2659 | 2651 | -12% | -1% | 2614 | -19% | -5% | 2523 | -22% | -9% | 14% of 2651 | +34901% |
