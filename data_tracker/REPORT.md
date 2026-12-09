# Coin tracker

Updated 2026-12-09 17:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7805 (each once, at first sight)
- Scam filter: 5722 pass, 2083 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2728 | 2720 | -12% | -1% | 2700 | -20% | -5% | 2596 | -23% | -9% | 14% of 2720 | +33792% |
| soltracker | 4018 | 3986 | -17% | -49% | 3894 | -29% | -59% | 3562 | -40% | -63% | 15% of 3989 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7805 | 7762 | -14% | -19% | 7651 | -26% | -47% | 7221 | -33% | -54% | 18% of 7769 | +11985% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2083 | 2075 | -7% | -3% | 2049 | -32% | -37% | 1934 | -33% | -50% | 22% of 2076 | +44535% |
| pass | 5722 | 5687 | -17% | -26% | 5602 | -23% | -48% | 5287 | -33% | -54% | 16% of 5693 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5003 | 4970 | -18% | -47% | 4871 | -31% | -59% | 4517 | -40% | -63% | 17% of 4974 | +100% |
| yes | 2802 | 2792 | -8% | -0% | 2780 | -17% | -3% | 2704 | -21% | -8% | 19% of 2795 | +32819% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 5051 | 5028 | -15% | -40% | 4937 | -29% | -56% | 4611 | -38% | -61% | 20% of 5035 | +98% |
| yes | 2728 | 2720 | -12% | -1% | 2700 | -20% | -5% | 2596 | -23% | -9% | 14% of 2720 | +33792% |
