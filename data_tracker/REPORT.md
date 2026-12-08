# Coin tracker

Updated 2026-12-08 21:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7358 (each once, at first sight)
- Scam filter: 5399 pass, 1959 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2638 | 2630 | -12% | -1% | 2587 | -19% | -4% | 2492 | -21% | -9% | 14% of 2630 | +35265% |
| soltracker | 3656 | 3640 | -16% | -48% | 3550 | -29% | -59% | 3255 | -39% | -64% | 15% of 3643 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7358 | 7330 | -14% | -16% | 7200 | -25% | -44% | 6817 | -32% | -53% | 18% of 7337 | +12729% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1959 | 1957 | -6% | -3% | 1930 | -31% | -29% | 1848 | -32% | -47% | 21% of 1958 | +47271% |
| pass | 5399 | 5373 | -16% | -23% | 5270 | -23% | -46% | 4969 | -32% | -54% | 17% of 5379 | +75% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4618 | 4599 | -17% | -46% | 4502 | -30% | -58% | 4178 | -39% | -64% | 17% of 4603 | +99% |
| yes | 2740 | 2731 | -8% | -0% | 2698 | -16% | -3% | 2639 | -20% | -7% | 19% of 2734 | +33814% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4706 | 4686 | -14% | -39% | 4599 | -29% | -55% | 4311 | -38% | -61% | 20% of 4693 | +97% |
| yes | 2638 | 2630 | -12% | -1% | 2587 | -19% | -4% | 2492 | -21% | -9% | 14% of 2630 | +35265% |
