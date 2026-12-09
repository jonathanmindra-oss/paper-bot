# Coin tracker

Updated 2026-12-09 15:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7751 (each once, at first sight)
- Scam filter: 5682 pass, 2069 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2718 | 2715 | -12% | -1% | 2695 | -20% | -5% | 2586 | -22% | -9% | 14% of 2715 | +33855% |
| soltracker | 3973 | 3955 | -17% | -49% | 3874 | -29% | -59% | 3538 | -40% | -63% | 15% of 3958 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7751 | 7726 | -14% | -19% | 7626 | -26% | -47% | 7187 | -33% | -54% | 18% of 7733 | +12024% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2069 | 2066 | -7% | -3% | 2042 | -32% | -37% | 1929 | -32% | -50% | 21% of 2067 | +44687% |
| pass | 5682 | 5660 | -17% | -26% | 5584 | -23% | -48% | 5258 | -33% | -54% | 16% of 5666 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4958 | 4937 | -17% | -47% | 4849 | -30% | -59% | 4490 | -40% | -63% | 17% of 4941 | +100% |
| yes | 2793 | 2789 | -8% | -0% | 2777 | -17% | -3% | 2697 | -21% | -7% | 19% of 2792 | +32854% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 5019 | 4997 | -15% | -40% | 4917 | -29% | -56% | 4587 | -38% | -61% | 20% of 5004 | +98% |
| yes | 2718 | 2715 | -12% | -1% | 2695 | -20% | -5% | 2586 | -22% | -9% | 14% of 2715 | +33855% |
