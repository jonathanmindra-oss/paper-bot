# Coin tracker

Updated 2026-12-09 17:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7827 (each once, at first sight)
- Scam filter: 5736 pass, 2091 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2733 | 2725 | -12% | -1% | 2705 | -20% | -5% | 2605 | -23% | -10% | 14% of 2725 | +33730% |
| soltracker | 4035 | 3998 | -17% | -49% | 3905 | -30% | -59% | 3580 | -40% | -63% | 15% of 4001 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7827 | 7779 | -14% | -19% | 7666 | -26% | -47% | 7248 | -33% | -54% | 18% of 7786 | +11962% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2091 | 2078 | -7% | -3% | 2053 | -32% | -37% | 1941 | -33% | -50% | 22% of 2079 | +44448% |
| pass | 5736 | 5701 | -17% | -26% | 5613 | -23% | -48% | 5307 | -33% | -54% | 16% of 5707 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5022 | 4982 | -18% | -47% | 4883 | -31% | -59% | 4537 | -40% | -63% | 17% of 4986 | +100% |
| yes | 2805 | 2797 | -8% | -0% | 2783 | -17% | -3% | 2711 | -21% | -8% | 19% of 2800 | +32783% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 26 | +33% |
| no | 5068 | 5028 | -15% | -40% | 4947 | -29% | -56% | 4629 | -38% | -61% | 20% of 5035 | +98% |
| yes | 2733 | 2725 | -12% | -1% | 2705 | -20% | -5% | 2605 | -23% | -10% | 14% of 2725 | +33730% |
