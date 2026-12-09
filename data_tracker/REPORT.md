# Coin tracker

Updated 2026-12-09 14:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7719 (each once, at first sight)
- Scam filter: 5655 pass, 2064 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2710 | 2708 | -12% | -1% | 2691 | -20% | -5% | 2575 | -22% | -9% | 14% of 2708 | +33905% |
| soltracker | 3949 | 3926 | -16% | -49% | 3850 | -29% | -59% | 3501 | -40% | -63% | 15% of 3929 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7719 | 7690 | -14% | -18% | 7598 | -25% | -47% | 7140 | -32% | -54% | 18% of 7697 | +12068% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2064 | 2059 | -6% | -3% | 2033 | -32% | -36% | 1916 | -32% | -49% | 21% of 2060 | +44884% |
| pass | 5655 | 5631 | -16% | -25% | 5565 | -23% | -48% | 5224 | -32% | -54% | 16% of 5637 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4930 | 4904 | -17% | -47% | 4824 | -30% | -59% | 4449 | -39% | -63% | 17% of 4908 | +100% |
| yes | 2789 | 2786 | -8% | -0% | 2774 | -17% | -3% | 2691 | -21% | -7% | 19% of 2789 | +32890% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4995 | 4968 | -15% | -40% | 4893 | -29% | -56% | 4551 | -38% | -61% | 20% of 4975 | +98% |
| yes | 2710 | 2708 | -12% | -1% | 2691 | -20% | -5% | 2575 | -22% | -9% | 14% of 2708 | +33905% |
