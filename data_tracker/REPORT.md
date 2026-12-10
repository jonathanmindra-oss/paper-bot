# Coin tracker

Updated 2026-12-10 00:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 8009 (each once, at first sight)
- Scam filter: 5872 pass, 2137 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2780 | 2774 | -13% | -1% | 2740 | -20% | -5% | 2657 | -23% | -10% | 14% of 2774 | +33299% |
| soltracker | 4172 | 4143 | -16% | -49% | 4056 | -29% | -60% | 3732 | -40% | -64% | 15% of 4146 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 8009 | 7970 | -14% | -20% | 7851 | -26% | -48% | 7448 | -33% | -54% | 18% of 7977 | +11682% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2137 | 2127 | -6% | -4% | 2098 | -32% | -38% | 1984 | -33% | -51% | 22% of 2128 | +43498% |
| pass | 5872 | 5843 | -17% | -27% | 5753 | -23% | -49% | 5464 | -33% | -55% | 16% of 5849 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5174 | 5142 | -17% | -47% | 5044 | -30% | -59% | 4696 | -40% | -64% | 17% of 5146 | +100% |
| yes | 2835 | 2828 | -8% | -0% | 2807 | -17% | -3% | 2752 | -21% | -8% | 19% of 2831 | +32503% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 14 | +2% | -59% | 0% of 26 | +30% |
| no | 5203 | 5170 | -15% | -40% | 5085 | -28% | -56% | 4777 | -39% | -61% | 20% of 5177 | +98% |
| yes | 2780 | 2774 | -13% | -1% | 2740 | -20% | -5% | 2657 | -23% | -10% | 14% of 2774 | +33299% |
