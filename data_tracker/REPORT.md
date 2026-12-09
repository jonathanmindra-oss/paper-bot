# Coin tracker

Updated 2026-12-09 06:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7584 (each once, at first sight)
- Scam filter: 5556 pass, 2028 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2687 | 2681 | -12% | -1% | 2652 | -19% | -5% | 2552 | -22% | -9% | 14% of 2681 | +34403% |
| soltracker | 3836 | 3811 | -17% | -48% | 3720 | -30% | -59% | 3402 | -40% | -63% | 15% of 3814 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7584 | 7549 | -14% | -18% | 7431 | -26% | -45% | 7018 | -32% | -53% | 18% of 7556 | +12337% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2028 | 2019 | -7% | -3% | 1982 | -32% | -32% | 1889 | -32% | -49% | 21% of 2020 | +46034% |
| pass | 5556 | 5530 | -17% | -25% | 5449 | -23% | -47% | 5129 | -32% | -54% | 16% of 5536 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4810 | 4782 | -18% | -47% | 4684 | -31% | -59% | 4343 | -39% | -63% | 17% of 4786 | +99% |
| yes | 2774 | 2767 | -8% | -0% | 2747 | -17% | -3% | 2675 | -21% | -7% | 19% of 2770 | +33212% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4883 | 4854 | -15% | -39% | 4765 | -29% | -56% | 4452 | -38% | -61% | 20% of 4861 | +97% |
| yes | 2687 | 2681 | -12% | -1% | 2652 | -19% | -5% | 2552 | -22% | -9% | 14% of 2681 | +34403% |
