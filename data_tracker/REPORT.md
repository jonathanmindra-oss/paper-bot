# Coin tracker

Updated 2026-12-07 11:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6584 (each once, at first sight)
- Scam filter: 4786 pass, 1798 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1234 | 1220 | -9% | -6% | 1159 | -33% | -32% | 1035 | -40% | -49% | 36% of 1224 | +67% |
| jup_trend | 2414 | 2409 | -11% | -1% | 2396 | -16% | -3% | 2266 | -20% | -7% | 12% of 2409 | +38070% |
| soltracker | 3102 | 3098 | -15% | -49% | 3038 | -28% | -60% | 2748 | -39% | -64% | 15% of 3101 | +115% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6584 | 6562 | -12% | -12% | 6430 | -24% | -41% | 5900 | -31% | -52% | 18% of 6569 | +14246% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1798 | 1789 | -5% | -2% | 1770 | -31% | -25% | 1635 | -32% | -39% | 20% of 1790 | +51534% |
| pass | 4786 | 4773 | -15% | -19% | 4660 | -21% | -45% | 4265 | -31% | -53% | 17% of 4779 | +77% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3995 | 3982 | -16% | -47% | 3880 | -29% | -59% | 3482 | -40% | -64% | 17% of 3986 | +105% |
| yes | 2589 | 2580 | -7% | -0% | 2550 | -15% | -3% | 2418 | -19% | -6% | 18% of 2583 | +35772% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4156 | 4139 | -13% | -38% | 4020 | -28% | -56% | 3620 | -38% | -61% | 21% of 4146 | +102% |
| yes | 2414 | 2409 | -11% | -1% | 2396 | -16% | -3% | 2266 | -20% | -7% | 12% of 2409 | +38070% |
