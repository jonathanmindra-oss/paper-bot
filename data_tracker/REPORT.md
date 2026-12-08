# Coin tracker

Updated 2026-12-08 23:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7403 (each once, at first sight)
- Scam filter: 5431 pass, 1972 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2647 | 2639 | -12% | -1% | 2599 | -19% | -4% | 2506 | -21% | -9% | 14% of 2639 | +35102% |
| soltracker | 3693 | 3663 | -16% | -48% | 3574 | -29% | -59% | 3289 | -39% | -64% | 15% of 3666 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7403 | 7362 | -14% | -16% | 7236 | -25% | -44% | 6863 | -32% | -53% | 18% of 7369 | +12666% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1972 | 1961 | -6% | -3% | 1941 | -32% | -30% | 1855 | -32% | -47% | 21% of 1962 | +47004% |
| pass | 5431 | 5401 | -16% | -23% | 5295 | -23% | -47% | 5008 | -32% | -54% | 17% of 5407 | +75% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4656 | 4624 | -17% | -46% | 4531 | -30% | -58% | 4215 | -39% | -64% | 17% of 4628 | +99% |
| yes | 2747 | 2738 | -8% | -0% | 2705 | -16% | -3% | 2648 | -20% | -7% | 19% of 2741 | +33726% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4742 | 4709 | -14% | -38% | 4623 | -29% | -55% | 4343 | -38% | -61% | 20% of 4716 | +97% |
| yes | 2647 | 2639 | -12% | -1% | 2599 | -19% | -4% | 2506 | -21% | -9% | 14% of 2639 | +35102% |
