# Coin tracker

Updated 2026-12-09 04:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7547 (each once, at first sight)
- Scam filter: 5531 pass, 2016 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2677 | 2673 | -12% | -1% | 2639 | -19% | -5% | 2541 | -22% | -9% | 14% of 2673 | +34572% |
| soltracker | 3809 | 3789 | -17% | -48% | 3664 | -29% | -59% | 3379 | -39% | -64% | 15% of 3792 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7547 | 7521 | -14% | -18% | 7363 | -25% | -45% | 6984 | -32% | -53% | 18% of 7528 | +12450% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2016 | 2011 | -7% | -3% | 1961 | -32% | -31% | 1885 | -32% | -49% | 21% of 2012 | +46526% |
| pass | 5531 | 5510 | -17% | -25% | 5402 | -23% | -47% | 5099 | -32% | -54% | 16% of 5516 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4781 | 4759 | -18% | -47% | 4625 | -30% | -59% | 4317 | -39% | -63% | 17% of 4763 | +100% |
| yes | 2766 | 2762 | -8% | -0% | 2738 | -17% | -3% | 2667 | -21% | -7% | 19% of 2765 | +33321% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4856 | 4834 | -15% | -39% | 4710 | -29% | -56% | 4429 | -38% | -61% | 20% of 4841 | +98% |
| yes | 2677 | 2673 | -12% | -1% | 2639 | -19% | -5% | 2541 | -22% | -9% | 14% of 2673 | +34572% |
