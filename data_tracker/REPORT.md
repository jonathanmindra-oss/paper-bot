# Coin tracker

Updated 2026-12-09 15:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7769 (each once, at first sight)
- Scam filter: 5693 pass, 2076 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2720 | 2715 | -12% | -1% | 2696 | -20% | -5% | 2587 | -22% | -9% | 14% of 2715 | +33842% |
| soltracker | 3989 | 3966 | -17% | -49% | 3874 | -29% | -59% | 3550 | -40% | -63% | 15% of 3969 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7769 | 7737 | -14% | -19% | 7627 | -26% | -47% | 7200 | -33% | -54% | 18% of 7744 | +12023% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2076 | 2068 | -7% | -3% | 2043 | -32% | -37% | 1930 | -33% | -50% | 22% of 2069 | +44665% |
| pass | 5693 | 5669 | -17% | -26% | 5584 | -23% | -48% | 5270 | -33% | -54% | 16% of 5675 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4974 | 4948 | -17% | -47% | 4849 | -30% | -59% | 4502 | -40% | -63% | 17% of 4952 | +100% |
| yes | 2795 | 2789 | -8% | -0% | 2778 | -17% | -3% | 2698 | -21% | -7% | 19% of 2792 | +32842% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 5035 | 5008 | -15% | -40% | 4917 | -29% | -56% | 4599 | -38% | -61% | 20% of 5015 | +98% |
| yes | 2720 | 2715 | -12% | -1% | 2696 | -20% | -5% | 2587 | -22% | -9% | 14% of 2715 | +33842% |
