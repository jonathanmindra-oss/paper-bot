# Coin tracker

Updated 2026-12-09 18:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7857 (each once, at first sight)
- Scam filter: 5758 pass, 2099 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2740 | 2733 | -13% | -1% | 2708 | -20% | -5% | 2611 | -23% | -10% | 14% of 2733 | +33692% |
| soltracker | 4058 | 4032 | -17% | -49% | 3927 | -28% | -59% | 3601 | -40% | -63% | 15% of 4035 | +110% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7857 | 7820 | -14% | -19% | 7691 | -25% | -47% | 7274 | -33% | -54% | 18% of 7827 | +11924% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2099 | 2090 | -7% | -4% | 2059 | -32% | -37% | 1946 | -33% | -50% | 22% of 2091 | +44318% |
| pass | 5758 | 5730 | -17% | -26% | 5632 | -23% | -48% | 5328 | -33% | -54% | 16% of 5736 | +77% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5047 | 5018 | -18% | -47% | 4905 | -30% | -59% | 4558 | -40% | -63% | 17% of 5022 | +101% |
| yes | 2810 | 2802 | -8% | -0% | 2786 | -17% | -3% | 2716 | -21% | -8% | 19% of 2805 | +32748% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 26 | +33% |
| no | 5091 | 5061 | -15% | -40% | 4969 | -28% | -56% | 4649 | -38% | -61% | 20% of 5068 | +99% |
| yes | 2740 | 2733 | -13% | -1% | 2708 | -20% | -5% | 2611 | -23% | -10% | 14% of 2733 | +33692% |
