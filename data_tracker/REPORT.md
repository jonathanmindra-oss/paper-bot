# Coin tracker

Updated 2026-12-08 19:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7300 (each once, at first sight)
- Scam filter: 5353 pass, 1947 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2624 | 2609 | -12% | -1% | 2571 | -18% | -4% | 2472 | -21% | -9% | 14% of 2609 | +35484% |
| soltracker | 3612 | 3592 | -16% | -48% | 3496 | -29% | -59% | 3221 | -39% | -64% | 15% of 3595 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7300 | 7264 | -13% | -16% | 7131 | -25% | -44% | 6763 | -31% | -53% | 18% of 7271 | +12852% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1947 | 1944 | -6% | -3% | 1914 | -32% | -29% | 1839 | -32% | -47% | 21% of 1945 | +47665% |
| pass | 5353 | 5320 | -16% | -23% | 5217 | -22% | -46% | 4924 | -31% | -54% | 17% of 5326 | +75% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4572 | 4549 | -17% | -46% | 4443 | -30% | -58% | 4134 | -39% | -64% | 17% of 4553 | +100% |
| yes | 2728 | 2715 | -8% | -0% | 2688 | -16% | -3% | 2629 | -20% | -7% | 19% of 2718 | +33939% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4662 | 4641 | -14% | -38% | 4546 | -29% | -55% | 4277 | -38% | -61% | 20% of 4648 | +97% |
| yes | 2624 | 2609 | -12% | -1% | 2571 | -18% | -4% | 2472 | -21% | -9% | 14% of 2609 | +35484% |
