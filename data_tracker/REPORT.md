# Coin tracker

Updated 2026-12-09 19:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7883 (each once, at first sight)
- Scam filter: 5775 pass, 2108 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2745 | 2739 | -13% | -1% | 2709 | -20% | -5% | 2622 | -23% | -10% | 14% of 2739 | +33680% |
| soltracker | 4080 | 4055 | -16% | -49% | 3937 | -28% | -59% | 3610 | -40% | -63% | 15% of 4058 | +110% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7883 | 7849 | -14% | -19% | 7702 | -25% | -47% | 7292 | -33% | -54% | 18% of 7856 | +11907% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2108 | 2098 | -6% | -4% | 2061 | -32% | -37% | 1946 | -33% | -50% | 22% of 2099 | +44276% |
| pass | 5775 | 5751 | -17% | -26% | 5641 | -23% | -48% | 5346 | -33% | -54% | 16% of 5757 | +77% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5069 | 5043 | -17% | -47% | 4916 | -30% | -59% | 4568 | -40% | -63% | 17% of 5047 | +101% |
| yes | 2814 | 2806 | -8% | -0% | 2786 | -17% | -3% | 2724 | -21% | -8% | 19% of 2809 | +32748% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 26 | +33% |
| no | 5112 | 5084 | -15% | -40% | 4979 | -28% | -56% | 4656 | -38% | -61% | 20% of 5091 | +99% |
| yes | 2745 | 2739 | -13% | -1% | 2709 | -20% | -5% | 2622 | -23% | -10% | 14% of 2739 | +33680% |
