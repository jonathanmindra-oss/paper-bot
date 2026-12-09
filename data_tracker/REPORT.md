# Coin tracker

Updated 2026-12-09 20:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7893 (each once, at first sight)
- Scam filter: 5784 pass, 2109 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2752 | 2741 | -13% | -1% | 2710 | -20% | -5% | 2627 | -23% | -10% | 14% of 2741 | +33667% |
| soltracker | 4083 | 4066 | -16% | -49% | 3947 | -28% | -60% | 3621 | -40% | -63% | 15% of 4069 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7893 | 7861 | -14% | -19% | 7713 | -25% | -47% | 7308 | -33% | -54% | 18% of 7868 | +11890% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2109 | 2101 | -6% | -4% | 2063 | -32% | -37% | 1952 | -33% | -51% | 22% of 2102 | +44233% |
| pass | 5784 | 5760 | -17% | -26% | 5650 | -23% | -48% | 5356 | -33% | -55% | 16% of 5766 | +77% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5075 | 5054 | -17% | -47% | 4927 | -30% | -59% | 4580 | -40% | -63% | 17% of 5058 | +100% |
| yes | 2818 | 2807 | -8% | -0% | 2786 | -17% | -3% | 2728 | -21% | -8% | 19% of 2810 | +32748% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 26 | +33% |
| no | 5115 | 5094 | -14% | -40% | 4989 | -28% | -56% | 4667 | -38% | -61% | 20% of 5101 | +99% |
| yes | 2752 | 2741 | -13% | -1% | 2710 | -20% | -5% | 2627 | -23% | -10% | 14% of 2741 | +33667% |
