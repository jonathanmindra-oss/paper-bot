# Coin tracker

Updated 2026-12-07 06:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6471 (each once, at first sight)
- Scam filter: 4695 pass, 1776 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1179 | 1159 | -9% | -8% | 1128 | -34% | -36% | 1012 | -40% | -49% | 36% of 1163 | +68% |
| jup_trend | 2399 | 2396 | -11% | -1% | 2355 | -16% | -3% | 2252 | -20% | -6% | 12% of 2396 | +38733% |
| soltracker | 3057 | 3037 | -15% | -49% | 2947 | -27% | -59% | 2690 | -39% | -64% | 15% of 3040 | +116% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6471 | 6429 | -12% | -13% | 6267 | -23% | -41% | 5807 | -31% | -51% | 17% of 6436 | +14615% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1776 | 1770 | -5% | -2% | 1737 | -30% | -24% | 1605 | -31% | -38% | 20% of 1771 | +52511% |
| pass | 4695 | 4659 | -15% | -20% | 4530 | -20% | -45% | 4202 | -31% | -53% | 16% of 4665 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3910 | 3879 | -16% | -47% | 3767 | -29% | -59% | 3412 | -40% | -64% | 17% of 3883 | +106% |
| yes | 2561 | 2550 | -7% | -0% | 2500 | -15% | -3% | 2395 | -18% | -6% | 18% of 2553 | +36487% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4058 | 4019 | -14% | -40% | 3898 | -28% | -56% | 3541 | -38% | -61% | 20% of 4026 | +103% |
| yes | 2399 | 2396 | -11% | -1% | 2355 | -16% | -3% | 2252 | -20% | -6% | 12% of 2396 | +38733% |
