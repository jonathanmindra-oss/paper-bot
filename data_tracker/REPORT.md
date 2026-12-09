# Coin tracker

Updated 2026-12-09 03:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7529 (each once, at first sight)
- Scam filter: 5516 pass, 2013 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2674 | 2669 | -12% | -1% | 2633 | -19% | -5% | 2536 | -22% | -9% | 14% of 2669 | +34650% |
| soltracker | 3792 | 3763 | -17% | -48% | 3654 | -29% | -59% | 3356 | -39% | -63% | 15% of 3766 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7529 | 7491 | -14% | -18% | 7347 | -25% | -45% | 6957 | -32% | -53% | 18% of 7498 | +12477% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2013 | 1999 | -7% | -3% | 1958 | -32% | -31% | 1874 | -32% | -48% | 21% of 2000 | +46597% |
| pass | 5516 | 5492 | -17% | -24% | 5389 | -23% | -47% | 5083 | -32% | -54% | 16% of 5498 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4763 | 4732 | -18% | -47% | 4613 | -30% | -59% | 4292 | -39% | -63% | 17% of 4736 | +100% |
| yes | 2766 | 2759 | -8% | -0% | 2734 | -17% | -3% | 2665 | -21% | -7% | 19% of 2762 | +33369% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4841 | 4808 | -15% | -39% | 4700 | -29% | -55% | 4407 | -38% | -61% | 20% of 4815 | +98% |
| yes | 2674 | 2669 | -12% | -1% | 2633 | -19% | -5% | 2536 | -22% | -9% | 14% of 2669 | +34650% |
