# Coin tracker

Updated 2026-12-08 20:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7337 (each once, at first sight)
- Scam filter: 5379 pass, 1958 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2630 | 2625 | -12% | -1% | 2581 | -19% | -4% | 2481 | -21% | -9% | 14% of 2625 | +35347% |
| soltracker | 3643 | 3620 | -16% | -48% | 3527 | -29% | -59% | 3248 | -39% | -64% | 15% of 3623 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7337 | 7305 | -14% | -16% | 7171 | -25% | -44% | 6799 | -32% | -53% | 18% of 7312 | +12781% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1958 | 1952 | -6% | -3% | 1926 | -31% | -29% | 1847 | -32% | -47% | 21% of 1953 | +47369% |
| pass | 5379 | 5353 | -16% | -23% | 5245 | -23% | -46% | 4952 | -31% | -54% | 17% of 5359 | +75% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4603 | 4579 | -17% | -46% | 4477 | -30% | -58% | 4163 | -39% | -64% | 17% of 4583 | +100% |
| yes | 2734 | 2726 | -8% | -0% | 2694 | -16% | -3% | 2636 | -20% | -7% | 19% of 2729 | +33864% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4693 | 4666 | -14% | -38% | 4576 | -28% | -55% | 4304 | -38% | -61% | 20% of 4673 | +97% |
| yes | 2630 | 2625 | -12% | -1% | 2581 | -19% | -4% | 2481 | -21% | -9% | 14% of 2625 | +35347% |
