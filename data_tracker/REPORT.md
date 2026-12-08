# Coin tracker

Updated 2026-12-08 22:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7382 (each once, at first sight)
- Scam filter: 5417 pass, 1965 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2640 | 2634 | -12% | -1% | 2591 | -19% | -4% | 2500 | -21% | -9% | 14% of 2634 | +35210% |
| soltracker | 3678 | 3653 | -16% | -48% | 3562 | -29% | -59% | 3280 | -39% | -64% | 15% of 3656 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7382 | 7347 | -14% | -16% | 7216 | -25% | -44% | 6849 | -32% | -53% | 18% of 7354 | +12701% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1965 | 1958 | -6% | -3% | 1934 | -32% | -29% | 1851 | -32% | -47% | 21% of 1959 | +47173% |
| pass | 5417 | 5389 | -16% | -23% | 5282 | -23% | -46% | 4998 | -32% | -54% | 17% of 5395 | +75% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4640 | 4612 | -17% | -46% | 4514 | -30% | -58% | 4205 | -39% | -64% | 17% of 4616 | +99% |
| yes | 2742 | 2735 | -8% | -0% | 2702 | -16% | -3% | 2644 | -20% | -7% | 19% of 2738 | +33764% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4728 | 4699 | -14% | -39% | 4611 | -29% | -55% | 4335 | -38% | -61% | 20% of 4706 | +97% |
| yes | 2640 | 2634 | -12% | -1% | 2591 | -19% | -4% | 2500 | -21% | -9% | 14% of 2634 | +35210% |
