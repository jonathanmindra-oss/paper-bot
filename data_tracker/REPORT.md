# Coin tracker

Updated 2026-12-09 16:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7770 (each once, at first sight)
- Scam filter: 5693 pass, 2077 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2721 | 2716 | -12% | -1% | 2696 | -20% | -5% | 2588 | -23% | -9% | 14% of 2716 | +33842% |
| soltracker | 3989 | 3966 | -17% | -49% | 3884 | -29% | -59% | 3550 | -40% | -63% | 15% of 3969 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7770 | 7738 | -14% | -19% | 7637 | -26% | -47% | 7201 | -33% | -54% | 18% of 7745 | +12007% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2077 | 2068 | -7% | -3% | 2045 | -32% | -37% | 1930 | -33% | -50% | 22% of 2069 | +44621% |
| pass | 5693 | 5670 | -17% | -26% | 5592 | -23% | -48% | 5271 | -33% | -54% | 16% of 5676 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4974 | 4949 | -17% | -47% | 4859 | -30% | -59% | 4502 | -40% | -63% | 17% of 4953 | +100% |
| yes | 2796 | 2789 | -8% | -0% | 2778 | -17% | -3% | 2699 | -21% | -7% | 19% of 2792 | +32842% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 5035 | 5008 | -15% | -40% | 4927 | -29% | -56% | 4599 | -38% | -61% | 20% of 5015 | +98% |
| yes | 2721 | 2716 | -12% | -1% | 2696 | -20% | -5% | 2588 | -23% | -9% | 14% of 2716 | +33842% |
