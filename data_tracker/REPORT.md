# Coin tracker

Updated 2026-12-09 11:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7664 (each once, at first sight)
- Scam filter: 5611 pass, 2053 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2703 | 2697 | -12% | -1% | 2682 | -20% | -5% | 2566 | -22% | -9% | 14% of 2697 | +34019% |
| soltracker | 3901 | 3883 | -17% | -49% | 3812 | -30% | -59% | 3462 | -40% | -64% | 15% of 3886 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7664 | 7637 | -14% | -18% | 7551 | -26% | -46% | 7092 | -32% | -54% | 18% of 7644 | +12142% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2053 | 2046 | -6% | -3% | 2019 | -33% | -34% | 1904 | -33% | -50% | 21% of 2047 | +45192% |
| pass | 5611 | 5591 | -17% | -25% | 5532 | -24% | -48% | 5188 | -32% | -54% | 16% of 5597 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4880 | 4858 | -18% | -47% | 4784 | -31% | -59% | 4408 | -40% | -64% | 17% of 4862 | +99% |
| yes | 2784 | 2779 | -8% | -0% | 2767 | -17% | -3% | 2684 | -21% | -7% | 19% of 2782 | +32973% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4947 | 4926 | -15% | -40% | 4855 | -29% | -56% | 4512 | -38% | -61% | 20% of 4933 | +97% |
| yes | 2703 | 2697 | -12% | -1% | 2682 | -20% | -5% | 2566 | -22% | -9% | 14% of 2697 | +34019% |
