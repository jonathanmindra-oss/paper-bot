# Coin tracker

Updated 2026-12-09 13:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7708 (each once, at first sight)
- Scam filter: 5646 pass, 2062 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2709 | 2708 | -12% | -1% | 2690 | -20% | -5% | 2571 | -22% | -9% | 14% of 2708 | +33917% |
| soltracker | 3939 | 3926 | -16% | -49% | 3847 | -29% | -59% | 3501 | -40% | -63% | 15% of 3929 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7708 | 7690 | -14% | -18% | 7594 | -25% | -46% | 7136 | -32% | -54% | 18% of 7697 | +12075% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2062 | 2059 | -6% | -3% | 2031 | -32% | -36% | 1915 | -32% | -50% | 21% of 2060 | +44928% |
| pass | 5646 | 5631 | -16% | -25% | 5563 | -23% | -48% | 5221 | -32% | -54% | 16% of 5637 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4919 | 4904 | -17% | -47% | 4821 | -30% | -59% | 4448 | -39% | -63% | 17% of 4908 | +100% |
| yes | 2789 | 2786 | -8% | -0% | 2773 | -17% | -3% | 2688 | -21% | -7% | 19% of 2789 | +32901% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4985 | 4968 | -15% | -40% | 4890 | -29% | -56% | 4551 | -38% | -61% | 20% of 4975 | +98% |
| yes | 2709 | 2708 | -12% | -1% | 2690 | -20% | -5% | 2571 | -22% | -9% | 14% of 2708 | +33917% |
