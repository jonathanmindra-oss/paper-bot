# Coin tracker

Updated 2026-12-07 04:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6431 (each once, at first sight)
- Scam filter: 4660 pass, 1771 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1159 | 1142 | -9% | -9% | 1123 | -34% | -36% | 1004 | -40% | -49% | 36% of 1146 | +68% |
| jup_trend | 2395 | 2383 | -11% | -1% | 2343 | -15% | -3% | 2247 | -20% | -6% | 12% of 2383 | +38931% |
| soltracker | 3040 | 3023 | -15% | -49% | 2912 | -27% | -60% | 2664 | -39% | -64% | 15% of 3026 | +116% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6431 | 6385 | -13% | -13% | 6215 | -23% | -41% | 5770 | -31% | -51% | 17% of 6392 | +14736% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1771 | 1765 | -5% | -2% | 1728 | -30% | -24% | 1595 | -31% | -36% | 20% of 1766 | +52782% |
| pass | 4660 | 4620 | -16% | -20% | 4487 | -20% | -45% | 4175 | -31% | -53% | 16% of 4626 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3881 | 3854 | -16% | -47% | 3725 | -28% | -59% | 3379 | -40% | -64% | 17% of 3858 | +106% |
| yes | 2550 | 2531 | -7% | -0% | 2490 | -15% | -3% | 2391 | -18% | -6% | 17% of 2534 | +36633% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4022 | 3988 | -14% | -40% | 3858 | -28% | -56% | 3509 | -38% | -61% | 20% of 3995 | +103% |
| yes | 2395 | 2383 | -11% | -1% | 2343 | -15% | -3% | 2247 | -20% | -6% | 12% of 2383 | +38931% |
