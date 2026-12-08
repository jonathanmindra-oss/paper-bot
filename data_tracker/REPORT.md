# Coin tracker

Updated 2026-12-08 17:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7254 (each once, at first sight)
- Scam filter: 5312 pass, 1942 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2605 | 2596 | -12% | -1% | 2566 | -18% | -4% | 2463 | -21% | -9% | 14% of 2596 | +35553% |
| soltracker | 3582 | 3561 | -16% | -48% | 3468 | -29% | -59% | 3185 | -39% | -64% | 15% of 3564 | +110% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7254 | 7220 | -13% | -16% | 7098 | -25% | -44% | 6719 | -31% | -53% | 18% of 7227 | +12911% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1942 | 1934 | -6% | -3% | 1905 | -32% | -29% | 1826 | -32% | -47% | 21% of 1935 | +47890% |
| pass | 5312 | 5286 | -16% | -23% | 5193 | -22% | -46% | 4893 | -31% | -53% | 17% of 5292 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4540 | 4516 | -17% | -46% | 4414 | -30% | -58% | 4096 | -39% | -64% | 17% of 4520 | +100% |
| yes | 2714 | 2704 | -8% | -0% | 2684 | -16% | -3% | 2623 | -20% | -7% | 19% of 2707 | +33990% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4635 | 4610 | -14% | -38% | 4518 | -29% | -55% | 4242 | -38% | -61% | 20% of 4617 | +98% |
| yes | 2605 | 2596 | -12% | -1% | 2566 | -18% | -4% | 2463 | -21% | -9% | 14% of 2596 | +35553% |
