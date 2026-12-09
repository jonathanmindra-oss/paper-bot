# Coin tracker

Updated 2026-12-09 01:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7469 (each once, at first sight)
- Scam filter: 5479 pass, 1990 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2659 | 2652 | -12% | -1% | 2617 | -19% | -5% | 2523 | -22% | -9% | 14% of 2652 | +34861% |
| soltracker | 3747 | 3719 | -17% | -48% | 3601 | -29% | -59% | 3333 | -39% | -64% | 15% of 3722 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7469 | 7430 | -14% | -17% | 7280 | -25% | -44% | 6922 | -32% | -53% | 18% of 7437 | +12590% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1990 | 1982 | -7% | -3% | 1946 | -32% | -30% | 1869 | -32% | -47% | 21% of 1983 | +46884% |
| pass | 5479 | 5448 | -16% | -24% | 5334 | -23% | -47% | 5053 | -32% | -54% | 17% of 5454 | +75% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4713 | 4683 | -18% | -47% | 4559 | -30% | -58% | 4262 | -39% | -63% | 17% of 4687 | +99% |
| yes | 2756 | 2747 | -8% | -0% | 2721 | -17% | -3% | 2660 | -21% | -7% | 19% of 2750 | +33529% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4796 | 4764 | -15% | -39% | 4649 | -29% | -55% | 4385 | -38% | -61% | 20% of 4771 | +97% |
| yes | 2659 | 2652 | -12% | -1% | 2617 | -19% | -5% | 2523 | -22% | -9% | 14% of 2652 | +34861% |
