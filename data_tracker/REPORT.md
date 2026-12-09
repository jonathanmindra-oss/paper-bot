# Coin tracker

Updated 2026-12-09 04:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7535 (each once, at first sight)
- Scam filter: 5521 pass, 2014 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2675 | 2673 | -12% | -1% | 2638 | -19% | -5% | 2540 | -22% | -9% | 14% of 2673 | +34585% |
| soltracker | 3798 | 3779 | -17% | -48% | 3664 | -29% | -59% | 3371 | -39% | -63% | 15% of 3782 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7535 | 7511 | -14% | -18% | 7362 | -25% | -45% | 6976 | -32% | -53% | 18% of 7518 | +12452% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2014 | 2006 | -7% | -3% | 1960 | -32% | -31% | 1882 | -32% | -49% | 21% of 2007 | +46550% |
| pass | 5521 | 5505 | -17% | -25% | 5402 | -23% | -47% | 5094 | -32% | -54% | 16% of 5511 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4769 | 4749 | -18% | -47% | 4625 | -30% | -59% | 4309 | -39% | -63% | 17% of 4753 | +100% |
| yes | 2766 | 2762 | -8% | -0% | 2737 | -17% | -3% | 2667 | -21% | -7% | 19% of 2765 | +33333% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4846 | 4824 | -15% | -39% | 4710 | -29% | -56% | 4422 | -38% | -61% | 20% of 4831 | +98% |
| yes | 2675 | 2673 | -12% | -1% | 2638 | -19% | -5% | 2540 | -22% | -9% | 14% of 2673 | +34585% |
