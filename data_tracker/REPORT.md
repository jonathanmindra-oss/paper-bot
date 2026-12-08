# Coin tracker

Updated 2026-12-08 01:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6939 (each once, at first sight)
- Scam filter: 5069 pass, 1870 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1133 | -40% | -50% | 36% of 1242 | +63% |
| jup_trend | 2528 | 2523 | -11% | -1% | 2476 | -17% | -4% | 2372 | -20% | -8% | 13% of 2523 | +36844% |
| soltracker | 3341 | 3322 | -15% | -48% | 3229 | -28% | -59% | 2985 | -40% | -64% | 15% of 3325 | +114% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6939 | 6911 | -13% | -14% | 6775 | -24% | -42% | 6327 | -32% | -52% | 18% of 6918 | +13524% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1870 | 1865 | -5% | -2% | 1840 | -31% | -27% | 1753 | -33% | -43% | 20% of 1866 | +49578% |
| pass | 5069 | 5046 | -15% | -21% | 4935 | -21% | -45% | 4574 | -31% | -54% | 17% of 5052 | +77% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4274 | 4251 | -16% | -46% | 4144 | -29% | -58% | 3809 | -40% | -64% | 17% of 4255 | +103% |
| yes | 2665 | 2660 | -7% | -0% | 2631 | -16% | -3% | 2518 | -20% | -7% | 19% of 2663 | +34674% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4397 | 4374 | -14% | -38% | 4285 | -28% | -55% | 3941 | -39% | -61% | 20% of 4381 | +100% |
| yes | 2528 | 2523 | -11% | -1% | 2476 | -17% | -4% | 2372 | -20% | -8% | 13% of 2523 | +36844% |
