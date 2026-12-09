# Coin tracker

Updated 2026-12-09 06:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7582 (each once, at first sight)
- Scam filter: 5554 pass, 2028 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2685 | 2679 | -12% | -1% | 2651 | -19% | -5% | 2549 | -22% | -9% | 14% of 2679 | +34416% |
| soltracker | 3836 | 3811 | -17% | -48% | 3701 | -30% | -59% | 3396 | -39% | -63% | 15% of 3814 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7582 | 7547 | -14% | -18% | 7411 | -25% | -45% | 7009 | -32% | -53% | 18% of 7554 | +12370% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2028 | 2019 | -7% | -3% | 1974 | -32% | -32% | 1887 | -32% | -49% | 21% of 2020 | +46220% |
| pass | 5554 | 5528 | -17% | -25% | 5437 | -23% | -47% | 5122 | -32% | -54% | 16% of 5534 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4810 | 4782 | -18% | -47% | 4665 | -31% | -59% | 4337 | -39% | -63% | 17% of 4786 | +100% |
| yes | 2772 | 2765 | -8% | -0% | 2746 | -17% | -3% | 2672 | -21% | -7% | 19% of 2768 | +33225% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4883 | 4854 | -15% | -39% | 4746 | -29% | -56% | 4446 | -38% | -61% | 20% of 4861 | +97% |
| yes | 2685 | 2679 | -12% | -1% | 2651 | -19% | -5% | 2549 | -22% | -9% | 14% of 2679 | +34416% |
