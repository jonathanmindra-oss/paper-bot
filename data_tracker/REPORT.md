# Coin tracker

Updated 2026-12-09 16:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7786 (each once, at first sight)
- Scam filter: 5707 pass, 2079 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2725 | 2716 | -12% | -1% | 2699 | -20% | -5% | 2591 | -23% | -9% | 14% of 2716 | +33804% |
| soltracker | 4001 | 3970 | -17% | -49% | 3894 | -29% | -59% | 3562 | -40% | -63% | 15% of 3973 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7786 | 7742 | -14% | -19% | 7650 | -26% | -47% | 7216 | -33% | -54% | 18% of 7749 | +11987% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2079 | 2068 | -7% | -3% | 2048 | -32% | -37% | 1934 | -33% | -50% | 22% of 2069 | +44556% |
| pass | 5707 | 5674 | -17% | -26% | 5602 | -23% | -48% | 5282 | -33% | -54% | 16% of 5680 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4986 | 4953 | -17% | -47% | 4871 | -31% | -59% | 4514 | -40% | -63% | 17% of 4957 | +100% |
| yes | 2800 | 2789 | -8% | -0% | 2779 | -17% | -3% | 2702 | -21% | -8% | 19% of 2792 | +32831% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 5035 | 5012 | -15% | -40% | 4937 | -29% | -56% | 4611 | -38% | -61% | 20% of 5019 | +98% |
| yes | 2725 | 2716 | -12% | -1% | 2699 | -20% | -5% | 2591 | -23% | -9% | 14% of 2716 | +33804% |
