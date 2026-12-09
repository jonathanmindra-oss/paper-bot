# Coin tracker

Updated 2026-12-09 07:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7604 (each once, at first sight)
- Scam filter: 5570 pass, 2034 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2691 | 2689 | -12% | -1% | 2667 | -20% | -5% | 2554 | -22% | -9% | 14% of 2689 | +34210% |
| soltracker | 3852 | 3841 | -17% | -49% | 3751 | -30% | -59% | 3423 | -40% | -63% | 15% of 3844 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7604 | 7587 | -14% | -18% | 7477 | -26% | -46% | 7041 | -32% | -53% | 18% of 7594 | +12261% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2034 | 2030 | -6% | -3% | 1993 | -32% | -33% | 1898 | -32% | -49% | 21% of 2031 | +45780% |
| pass | 5570 | 5557 | -17% | -25% | 5484 | -23% | -47% | 5143 | -32% | -54% | 16% of 5563 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4827 | 4815 | -17% | -47% | 4719 | -31% | -59% | 4365 | -39% | -63% | 17% of 4819 | +99% |
| yes | 2777 | 2772 | -8% | -0% | 2758 | -17% | -3% | 2676 | -21% | -7% | 19% of 2775 | +33080% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4899 | 4884 | -15% | -40% | 4796 | -29% | -56% | 4473 | -38% | -61% | 20% of 4891 | +97% |
| yes | 2691 | 2689 | -12% | -1% | 2667 | -20% | -5% | 2554 | -22% | -9% | 14% of 2689 | +34210% |
