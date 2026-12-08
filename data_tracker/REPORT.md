# Coin tracker

Updated 2026-12-08 18:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7280 (each once, at first sight)
- Scam filter: 5333 pass, 1947 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2611 | 2605 | -12% | -1% | 2568 | -18% | -4% | 2469 | -21% | -9% | 14% of 2605 | +35525% |
| soltracker | 3603 | 3579 | -16% | -48% | 3485 | -29% | -59% | 3213 | -39% | -64% | 15% of 3582 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7280 | 7247 | -13% | -16% | 7117 | -25% | -44% | 6752 | -31% | -53% | 18% of 7254 | +12877% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1947 | 1941 | -6% | -3% | 1910 | -32% | -29% | 1838 | -32% | -47% | 21% of 1942 | +47764% |
| pass | 5333 | 5306 | -16% | -23% | 5207 | -22% | -46% | 4914 | -31% | -54% | 17% of 5312 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4561 | 4536 | -17% | -46% | 4432 | -30% | -58% | 4124 | -39% | -64% | 17% of 4540 | +100% |
| yes | 2719 | 2711 | -8% | -0% | 2685 | -16% | -3% | 2628 | -20% | -7% | 19% of 2714 | +33977% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4655 | 4628 | -14% | -38% | 4535 | -29% | -55% | 4269 | -38% | -61% | 20% of 4635 | +97% |
| yes | 2611 | 2605 | -12% | -1% | 2568 | -18% | -4% | 2469 | -21% | -9% | 14% of 2605 | +35525% |
