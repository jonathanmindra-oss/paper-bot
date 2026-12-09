# Coin tracker

Updated 2026-12-09 14:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7730 (each once, at first sight)
- Scam filter: 5664 pass, 2066 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2712 | 2708 | -12% | -1% | 2693 | -20% | -5% | 2577 | -22% | -9% | 14% of 2708 | +33880% |
| soltracker | 3958 | 3936 | -16% | -49% | 3850 | -29% | -59% | 3511 | -40% | -63% | 15% of 3939 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7730 | 7700 | -14% | -19% | 7600 | -25% | -47% | 7151 | -32% | -54% | 18% of 7707 | +12065% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2066 | 2061 | -6% | -3% | 2033 | -32% | -36% | 1921 | -32% | -50% | 21% of 2062 | +44884% |
| pass | 5664 | 5639 | -17% | -25% | 5567 | -23% | -48% | 5230 | -32% | -54% | 16% of 5645 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4940 | 4914 | -17% | -47% | 4825 | -30% | -59% | 4459 | -39% | -63% | 17% of 4918 | +100% |
| yes | 2790 | 2786 | -8% | -0% | 2775 | -17% | -3% | 2692 | -21% | -7% | 19% of 2789 | +32878% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 5004 | 4978 | -15% | -40% | 4893 | -29% | -56% | 4560 | -38% | -61% | 20% of 4985 | +98% |
| yes | 2712 | 2708 | -12% | -1% | 2693 | -20% | -5% | 2577 | -22% | -9% | 14% of 2708 | +33880% |
