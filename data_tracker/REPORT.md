# Coin tracker

Updated 2026-12-08 17:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7242 (each once, at first sight)
- Scam filter: 5300 pass, 1942 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2599 | 2588 | -12% | -1% | 2566 | -18% | -4% | 2456 | -21% | -8% | 14% of 2588 | +35553% |
| soltracker | 3576 | 3549 | -16% | -48% | 3462 | -29% | -59% | 3175 | -39% | -64% | 15% of 3552 | +110% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7242 | 7200 | -13% | -16% | 7092 | -25% | -43% | 6702 | -31% | -53% | 18% of 7207 | +12922% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1942 | 1930 | -6% | -3% | 1904 | -32% | -29% | 1826 | -32% | -47% | 21% of 1931 | +47915% |
| pass | 5300 | 5270 | -16% | -23% | 5188 | -22% | -46% | 4876 | -31% | -53% | 17% of 5276 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4534 | 4501 | -17% | -46% | 4408 | -30% | -58% | 4084 | -39% | -64% | 17% of 4505 | +100% |
| yes | 2708 | 2699 | -7% | -0% | 2684 | -16% | -3% | 2618 | -20% | -7% | 19% of 2702 | +33990% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4629 | 4598 | -14% | -38% | 4512 | -29% | -55% | 4232 | -38% | -61% | 20% of 4605 | +98% |
| yes | 2599 | 2588 | -12% | -1% | 2566 | -18% | -4% | 2456 | -21% | -8% | 14% of 2588 | +35553% |
