# Coin tracker

Updated 2026-12-09 03:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7529 (each once, at first sight)
- Scam filter: 5516 pass, 2013 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2674 | 2672 | -12% | -1% | 2635 | -19% | -5% | 2538 | -22% | -9% | 14% of 2672 | +34624% |
| soltracker | 3792 | 3779 | -17% | -48% | 3654 | -29% | -59% | 3371 | -39% | -63% | 15% of 3782 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7529 | 7510 | -14% | -18% | 7349 | -25% | -45% | 6974 | -32% | -53% | 18% of 7517 | +12474% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2013 | 2006 | -7% | -3% | 1958 | -32% | -31% | 1882 | -32% | -49% | 21% of 2007 | +46597% |
| pass | 5516 | 5504 | -17% | -25% | 5391 | -23% | -47% | 5092 | -32% | -54% | 16% of 5510 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4763 | 4749 | -18% | -47% | 4613 | -30% | -59% | 4307 | -39% | -63% | 17% of 4753 | +100% |
| yes | 2766 | 2761 | -8% | -0% | 2736 | -17% | -3% | 2667 | -21% | -7% | 19% of 2764 | +33345% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4841 | 4824 | -15% | -39% | 4700 | -29% | -55% | 4422 | -38% | -61% | 20% of 4831 | +98% |
| yes | 2674 | 2672 | -12% | -1% | 2635 | -19% | -5% | 2538 | -22% | -9% | 14% of 2672 | +34624% |
