# Coin tracker

Updated 2026-12-09 02:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7517 (each once, at first sight)
- Scam filter: 5510 pass, 2007 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2672 | 2667 | -12% | -1% | 2629 | -19% | -5% | 2534 | -22% | -9% | 14% of 2667 | +34703% |
| soltracker | 3782 | 3750 | -17% | -48% | 3629 | -29% | -59% | 3349 | -39% | -63% | 15% of 3753 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7517 | 7476 | -14% | -18% | 7318 | -25% | -45% | 6948 | -32% | -53% | 18% of 7483 | +12526% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2007 | 1993 | -7% | -3% | 1955 | -32% | -31% | 1873 | -32% | -47% | 21% of 1994 | +46668% |
| pass | 5510 | 5483 | -17% | -24% | 5363 | -23% | -47% | 5075 | -32% | -54% | 16% of 5489 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4753 | 4718 | -18% | -47% | 4588 | -30% | -58% | 4284 | -39% | -63% | 17% of 4722 | +100% |
| yes | 2764 | 2758 | -8% | -0% | 2730 | -17% | -3% | 2664 | -21% | -7% | 19% of 2761 | +33418% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4831 | 4795 | -15% | -39% | 4675 | -29% | -55% | 4400 | -38% | -61% | 20% of 4802 | +97% |
| yes | 2672 | 2667 | -12% | -1% | 2629 | -19% | -5% | 2534 | -22% | -9% | 14% of 2667 | +34703% |
