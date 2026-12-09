# Coin tracker

Updated 2026-12-09 21:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7908 (each once, at first sight)
- Scam filter: 5795 pass, 2113 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2755 | 2753 | -13% | -1% | 2717 | -20% | -5% | 2634 | -23% | -10% | 14% of 2753 | +33581% |
| soltracker | 4095 | 4081 | -16% | -49% | 3971 | -29% | -60% | 3654 | -40% | -63% | 15% of 4084 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7908 | 7888 | -14% | -19% | 7744 | -25% | -47% | 7348 | -33% | -54% | 18% of 7895 | +11843% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2113 | 2108 | -6% | -4% | 2068 | -32% | -37% | 1958 | -33% | -51% | 22% of 2109 | +44126% |
| pass | 5795 | 5780 | -17% | -26% | 5676 | -23% | -49% | 5390 | -33% | -55% | 16% of 5786 | +77% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5088 | 5072 | -17% | -47% | 4955 | -30% | -59% | 4613 | -40% | -63% | 17% of 5076 | +100% |
| yes | 2820 | 2816 | -8% | -0% | 2789 | -17% | -3% | 2735 | -21% | -8% | 19% of 2819 | +32713% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 26 | +33% |
| no | 5127 | 5109 | -15% | -40% | 5013 | -28% | -56% | 4700 | -38% | -61% | 20% of 5116 | +98% |
| yes | 2755 | 2753 | -13% | -1% | 2717 | -20% | -5% | 2634 | -23% | -10% | 14% of 2753 | +33581% |
