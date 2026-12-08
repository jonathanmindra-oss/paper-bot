# Coin tracker

Updated 2026-12-08 16:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7209 (each once, at first sight)
- Scam filter: 5278 pass, 1931 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2590 | 2582 | -12% | -1% | 2563 | -18% | -4% | 2447 | -21% | -8% | 14% of 2582 | +35594% |
| soltracker | 3552 | 3537 | -16% | -48% | 3454 | -29% | -59% | 3154 | -39% | -64% | 15% of 3540 | +110% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7209 | 7182 | -13% | -16% | 7081 | -25% | -43% | 6672 | -31% | -52% | 18% of 7189 | +12942% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1931 | 1928 | -6% | -3% | 1903 | -32% | -29% | 1822 | -32% | -46% | 21% of 1929 | +47940% |
| pass | 5278 | 5254 | -16% | -23% | 5178 | -22% | -46% | 4850 | -31% | -53% | 17% of 5260 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4505 | 4488 | -17% | -46% | 4399 | -30% | -58% | 4061 | -39% | -64% | 17% of 4492 | +100% |
| yes | 2704 | 2694 | -7% | -0% | 2682 | -16% | -3% | 2611 | -20% | -7% | 19% of 2697 | +34015% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4605 | 4586 | -14% | -38% | 4504 | -29% | -55% | 4211 | -38% | -61% | 20% of 4593 | +98% |
| yes | 2590 | 2582 | -12% | -1% | 2563 | -18% | -4% | 2447 | -21% | -8% | 14% of 2582 | +35594% |
