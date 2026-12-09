# Coin tracker

Updated 2026-12-09 17:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7807 (each once, at first sight)
- Scam filter: 5724 pass, 2083 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2730 | 2723 | -12% | -1% | 2702 | -20% | -5% | 2599 | -23% | -9% | 14% of 2723 | +33767% |
| soltracker | 4018 | 3986 | -17% | -49% | 3899 | -30% | -59% | 3574 | -40% | -63% | 15% of 3989 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7807 | 7765 | -14% | -19% | 7657 | -26% | -47% | 7236 | -33% | -54% | 18% of 7772 | +11976% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2083 | 2076 | -7% | -3% | 2052 | -32% | -37% | 1941 | -33% | -50% | 22% of 2077 | +44470% |
| pass | 5724 | 5689 | -17% | -26% | 5605 | -23% | -48% | 5295 | -33% | -54% | 16% of 5695 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5005 | 4970 | -18% | -47% | 4876 | -31% | -59% | 4531 | -40% | -63% | 17% of 4974 | +100% |
| yes | 2802 | 2795 | -8% | -0% | 2781 | -17% | -3% | 2705 | -21% | -8% | 19% of 2798 | +32807% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 5051 | 5028 | -15% | -40% | 4941 | -29% | -56% | 4623 | -38% | -61% | 20% of 5035 | +98% |
| yes | 2730 | 2723 | -12% | -1% | 2702 | -20% | -5% | 2599 | -23% | -9% | 14% of 2723 | +33767% |
