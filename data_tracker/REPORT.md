# Coin tracker

Updated 2026-12-09 10:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7644 (each once, at first sight)
- Scam filter: 5597 pass, 2047 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2697 | 2695 | -12% | -1% | 2677 | -20% | -5% | 2563 | -22% | -9% | 14% of 2695 | +34082% |
| soltracker | 3886 | 3873 | -17% | -49% | 3807 | -30% | -59% | 3458 | -40% | -64% | 15% of 3876 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7644 | 7625 | -14% | -18% | 7541 | -26% | -46% | 7085 | -32% | -54% | 18% of 7632 | +12158% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2047 | 2042 | -6% | -3% | 2015 | -33% | -34% | 1904 | -33% | -50% | 22% of 2043 | +45281% |
| pass | 5597 | 5583 | -17% | -25% | 5526 | -23% | -48% | 5181 | -32% | -54% | 16% of 5589 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4862 | 4848 | -17% | -47% | 4778 | -31% | -59% | 4403 | -40% | -64% | 17% of 4852 | +99% |
| yes | 2782 | 2777 | -8% | -0% | 2763 | -17% | -3% | 2682 | -21% | -7% | 19% of 2780 | +33020% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4933 | 4916 | -15% | -40% | 4850 | -29% | -56% | 4508 | -38% | -61% | 20% of 4923 | +97% |
| yes | 2697 | 2695 | -12% | -1% | 2677 | -20% | -5% | 2563 | -22% | -9% | 14% of 2695 | +34082% |
