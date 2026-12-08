# Coin tracker

Updated 2026-12-08 20:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7324 (each once, at first sight)
- Scam filter: 5368 pass, 1956 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2629 | 2624 | -12% | -1% | 2580 | -18% | -4% | 2481 | -21% | -9% | 14% of 2624 | +35360% |
| soltracker | 3631 | 3620 | -16% | -48% | 3511 | -29% | -59% | 3248 | -39% | -64% | 15% of 3623 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7324 | 7304 | -14% | -16% | 7154 | -25% | -44% | 6799 | -32% | -53% | 18% of 7311 | +12811% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1956 | 1952 | -6% | -3% | 1921 | -31% | -29% | 1847 | -32% | -47% | 21% of 1953 | +47492% |
| pass | 5368 | 5352 | -16% | -23% | 5233 | -22% | -46% | 4952 | -31% | -54% | 17% of 5358 | +75% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4591 | 4579 | -17% | -46% | 4461 | -30% | -58% | 4163 | -39% | -64% | 17% of 4583 | +100% |
| yes | 2733 | 2725 | -8% | -0% | 2693 | -16% | -3% | 2636 | -20% | -7% | 19% of 2728 | +33876% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4681 | 4666 | -14% | -38% | 4560 | -28% | -55% | 4304 | -38% | -61% | 20% of 4673 | +97% |
| yes | 2629 | 2624 | -12% | -1% | 2580 | -18% | -4% | 2481 | -21% | -9% | 14% of 2624 | +35360% |
