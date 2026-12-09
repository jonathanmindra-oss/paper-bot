# Coin tracker

Updated 2026-12-09 14:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7733 (each once, at first sight)
- Scam filter: 5666 pass, 2067 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2715 | 2709 | -12% | -1% | 2693 | -20% | -5% | 2579 | -22% | -9% | 14% of 2709 | +33880% |
| soltracker | 3958 | 3936 | -16% | -49% | 3857 | -29% | -59% | 3511 | -40% | -63% | 15% of 3939 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7733 | 7701 | -14% | -19% | 7607 | -26% | -47% | 7153 | -32% | -54% | 18% of 7708 | +12054% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2067 | 2061 | -6% | -3% | 2038 | -32% | -37% | 1921 | -32% | -50% | 21% of 2062 | +44774% |
| pass | 5666 | 5640 | -17% | -25% | 5569 | -23% | -48% | 5232 | -32% | -54% | 16% of 5646 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4941 | 4915 | -17% | -47% | 4832 | -30% | -59% | 4461 | -39% | -63% | 17% of 4919 | +100% |
| yes | 2792 | 2786 | -8% | -0% | 2775 | -17% | -3% | 2692 | -21% | -7% | 19% of 2789 | +32878% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 5004 | 4978 | -15% | -40% | 4900 | -29% | -56% | 4560 | -38% | -61% | 20% of 4985 | +98% |
| yes | 2715 | 2709 | -12% | -1% | 2693 | -20% | -5% | 2579 | -22% | -9% | 14% of 2709 | +33880% |
