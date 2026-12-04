# Coin tracker

Updated 2026-12-04 13:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4541 (each once, at first sight)
- Scam filter: 3259 pass, 1282 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 732 | 723 | -5% | -10% | 682 | -34% | -42% | 550 | -50% | -69% | 34% of 727 | +75% |
| jup_trend | 1932 | 1930 | -10% | -1% | 1909 | -14% | -3% | 1744 | -16% | -4% | 9% of 1930 | +47767% |
| soltracker | 1999 | 1987 | -11% | -50% | 1901 | -19% | -59% | 1508 | -38% | -63% | 13% of 1988 | +131% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4541 | 4519 | -10% | -7% | 4372 | -18% | -32% | 3688 | -28% | -44% | 14% of 4524 | +20923% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1282 | 1278 | -3% | -1% | 1241 | -25% | -9% | 1094 | -27% | -19% | 16% of 1278 | +73501% |
| pass | 3259 | 3241 | -13% | -12% | 3131 | -15% | -38% | 2594 | -29% | -49% | 14% of 3246 | +83% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2509 | 2496 | -12% | -48% | 2386 | -23% | -60% | 1906 | -41% | -65% | 15% of 2498 | +119% |
| yes | 2032 | 2023 | -7% | -0% | 1986 | -11% | -2% | 1782 | -15% | -4% | 13% of 2026 | +45917% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2595 | 2575 | -10% | -42% | 2449 | -21% | -57% | 1944 | -39% | -63% | 18% of 2580 | +117% |
| yes | 1932 | 1930 | -10% | -1% | 1909 | -14% | -3% | 1744 | -16% | -4% | 9% of 1930 | +47767% |
