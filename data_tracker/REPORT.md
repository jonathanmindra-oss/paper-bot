# Coin tracker

Updated 2026-12-09 19:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7889 (each once, at first sight)
- Scam filter: 5781 pass, 2108 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2751 | 2740 | -13% | -1% | 2709 | -20% | -5% | 2625 | -23% | -10% | 14% of 2740 | +33680% |
| soltracker | 4080 | 4055 | -16% | -49% | 3947 | -28% | -60% | 3621 | -40% | -63% | 15% of 4058 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7889 | 7850 | -14% | -19% | 7712 | -25% | -47% | 7306 | -33% | -54% | 18% of 7857 | +11891% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2108 | 2098 | -6% | -4% | 2063 | -32% | -37% | 1952 | -33% | -51% | 22% of 2099 | +44233% |
| pass | 5781 | 5752 | -17% | -26% | 5649 | -23% | -48% | 5354 | -33% | -54% | 16% of 5758 | +77% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5072 | 5043 | -17% | -47% | 4926 | -30% | -59% | 4580 | -40% | -63% | 17% of 5047 | +100% |
| yes | 2817 | 2807 | -8% | -0% | 2786 | -17% | -3% | 2726 | -21% | -8% | 19% of 2810 | +32748% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 26 | +33% |
| no | 5112 | 5084 | -15% | -40% | 4989 | -28% | -56% | 4667 | -38% | -61% | 20% of 5091 | +99% |
| yes | 2751 | 2740 | -13% | -1% | 2709 | -20% | -5% | 2625 | -23% | -10% | 14% of 2740 | +33680% |
