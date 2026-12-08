# Coin tracker

Updated 2026-12-08 20:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7315 (each once, at first sight)
- Scam filter: 5362 pass, 1953 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2628 | 2617 | -12% | -1% | 2576 | -19% | -4% | 2479 | -21% | -9% | 14% of 2617 | +35415% |
| soltracker | 3623 | 3600 | -16% | -48% | 3501 | -29% | -59% | 3229 | -39% | -64% | 15% of 3603 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7315 | 7279 | -13% | -16% | 7141 | -25% | -44% | 6778 | -31% | -53% | 18% of 7286 | +12834% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1953 | 1946 | -6% | -3% | 1916 | -31% | -29% | 1841 | -32% | -47% | 21% of 1947 | +47615% |
| pass | 5362 | 5333 | -16% | -23% | 5225 | -22% | -46% | 4937 | -31% | -54% | 17% of 5339 | +75% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4583 | 4558 | -17% | -46% | 4449 | -30% | -58% | 4144 | -39% | -64% | 17% of 4562 | +100% |
| yes | 2732 | 2721 | -8% | -0% | 2692 | -16% | -3% | 2634 | -20% | -7% | 19% of 2724 | +33889% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4673 | 4648 | -14% | -38% | 4551 | -28% | -55% | 4285 | -38% | -61% | 20% of 4655 | +97% |
| yes | 2628 | 2617 | -12% | -1% | 2576 | -19% | -4% | 2479 | -21% | -9% | 14% of 2617 | +35415% |
