# Coin tracker

Updated 2026-12-04 13:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4535 (each once, at first sight)
- Scam filter: 3254 pass, 1281 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 731 | 721 | -5% | -10% | 681 | -34% | -42% | 550 | -50% | -69% | 34% of 725 | +75% |
| jup_trend | 1932 | 1930 | -10% | -1% | 1909 | -14% | -3% | 1744 | -16% | -4% | 9% of 1930 | +47767% |
| soltracker | 1993 | 1977 | -11% | -50% | 1901 | -19% | -59% | 1508 | -38% | -63% | 13% of 1978 | +131% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4535 | 4508 | -10% | -7% | 4371 | -18% | -32% | 3688 | -28% | -44% | 14% of 4513 | +20927% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1281 | 1276 | -3% | -1% | 1241 | -25% | -9% | 1094 | -27% | -19% | 16% of 1276 | +73501% |
| pass | 3254 | 3232 | -13% | -11% | 3130 | -15% | -38% | 2594 | -29% | -49% | 14% of 3237 | +83% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2503 | 2486 | -12% | -48% | 2385 | -23% | -60% | 1906 | -41% | -65% | 15% of 2488 | +119% |
| yes | 2032 | 2022 | -7% | -0% | 1986 | -11% | -2% | 1782 | -15% | -4% | 13% of 2025 | +45917% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2589 | 2564 | -10% | -42% | 2448 | -21% | -57% | 1944 | -39% | -63% | 18% of 2569 | +117% |
| yes | 1932 | 1930 | -10% | -1% | 1909 | -14% | -3% | 1744 | -16% | -4% | 9% of 1930 | +47767% |
