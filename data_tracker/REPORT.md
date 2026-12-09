# Coin tracker

Updated 2026-12-09 11:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7657 (each once, at first sight)
- Scam filter: 5607 pass, 2050 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2700 | 2696 | -12% | -1% | 2679 | -20% | -5% | 2565 | -22% | -9% | 14% of 2696 | +34057% |
| soltracker | 3896 | 3873 | -17% | -49% | 3812 | -30% | -59% | 3458 | -40% | -64% | 15% of 3876 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7657 | 7626 | -14% | -18% | 7548 | -26% | -46% | 7087 | -32% | -54% | 18% of 7633 | +12147% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2050 | 2043 | -6% | -3% | 2019 | -33% | -34% | 1904 | -33% | -50% | 22% of 2044 | +45192% |
| pass | 5607 | 5583 | -17% | -25% | 5529 | -23% | -48% | 5183 | -32% | -54% | 16% of 5589 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4874 | 4848 | -17% | -47% | 4783 | -31% | -59% | 4404 | -40% | -64% | 17% of 4852 | +99% |
| yes | 2783 | 2778 | -8% | -0% | 2765 | -17% | -3% | 2683 | -21% | -7% | 19% of 2781 | +32996% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4943 | 4916 | -15% | -40% | 4855 | -29% | -56% | 4508 | -38% | -61% | 20% of 4923 | +97% |
| yes | 2700 | 2696 | -12% | -1% | 2679 | -20% | -5% | 2565 | -22% | -9% | 14% of 2696 | +34057% |
