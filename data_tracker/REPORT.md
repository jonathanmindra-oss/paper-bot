# Coin tracker

Updated 2026-12-09 07:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7595 (each once, at first sight)
- Scam filter: 5564 pass, 2031 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2690 | 2685 | -12% | -1% | 2659 | -19% | -5% | 2553 | -22% | -9% | 14% of 2685 | +34313% |
| soltracker | 3844 | 3833 | -17% | -49% | 3732 | -30% | -59% | 3412 | -40% | -64% | 15% of 3836 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7595 | 7575 | -14% | -18% | 7450 | -26% | -45% | 7029 | -32% | -53% | 18% of 7582 | +12306% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2031 | 2027 | -6% | -3% | 1984 | -32% | -32% | 1894 | -32% | -49% | 21% of 2028 | +45987% |
| pass | 5564 | 5548 | -17% | -25% | 5466 | -23% | -47% | 5135 | -32% | -54% | 16% of 5554 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4819 | 4806 | -17% | -47% | 4697 | -31% | -59% | 4353 | -39% | -63% | 17% of 4810 | +99% |
| yes | 2776 | 2769 | -8% | -0% | 2753 | -17% | -3% | 2676 | -21% | -7% | 19% of 2772 | +33140% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4891 | 4876 | -15% | -40% | 4777 | -29% | -56% | 4462 | -38% | -61% | 20% of 4883 | +97% |
| yes | 2690 | 2685 | -12% | -1% | 2659 | -19% | -5% | 2553 | -22% | -9% | 14% of 2685 | +34313% |
