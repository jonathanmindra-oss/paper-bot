# Coin tracker

Updated 2026-12-09 04:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7549 (each once, at first sight)
- Scam filter: 5533 pass, 2016 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2679 | 2674 | -12% | -1% | 2640 | -19% | -5% | 2542 | -22% | -9% | 14% of 2674 | +34558% |
| soltracker | 3809 | 3789 | -17% | -48% | 3676 | -29% | -59% | 3379 | -39% | -64% | 15% of 3792 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7549 | 7522 | -14% | -18% | 7376 | -25% | -45% | 6985 | -32% | -53% | 18% of 7529 | +12428% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2016 | 2012 | -7% | -3% | 1964 | -32% | -31% | 1885 | -32% | -49% | 21% of 2013 | +46455% |
| pass | 5533 | 5510 | -17% | -25% | 5412 | -23% | -47% | 5100 | -32% | -54% | 16% of 5516 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4781 | 4759 | -18% | -47% | 4637 | -30% | -59% | 4317 | -39% | -63% | 17% of 4763 | +100% |
| yes | 2768 | 2763 | -8% | -0% | 2739 | -17% | -3% | 2668 | -21% | -7% | 19% of 2766 | +33309% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4856 | 4834 | -15% | -39% | 4722 | -29% | -56% | 4429 | -38% | -61% | 20% of 4841 | +98% |
| yes | 2679 | 2674 | -12% | -1% | 2640 | -19% | -5% | 2542 | -22% | -9% | 14% of 2674 | +34558% |
