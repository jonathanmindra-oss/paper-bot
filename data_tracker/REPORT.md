# Coin tracker

Updated 2026-12-18 23:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 13417 (each once, at first sight)
- Scam filter: 9520 pass, 3897 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3894 | 3886 | -16% | -3% | 3857 | -27% | -15% | 3787 | -31% | -26% | 19% of 3886 | +23679% |
| soltracker | 8528 | 8493 | -19% | -51% | 8372 | -31% | -61% | 8000 | -36% | -65% | 16% of 8500 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 13417 | 13371 | -17% | -38% | 13225 | -29% | -56% | 12787 | -34% | -61% | 18% of 13382 | +6976% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3897 | 3879 | -12% | -29% | 3824 | -39% | -60% | 3678 | -41% | -65% | 23% of 3883 | +23911% |
| pass | 9520 | 9492 | -19% | -40% | 9401 | -25% | -55% | 9109 | -32% | -60% | 16% of 9499 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9801 | 9765 | -20% | -51% | 9640 | -32% | -61% | 9245 | -37% | -65% | 17% of 9773 | +102% |
| yes | 3616 | 3606 | -9% | -1% | 3585 | -22% | -6% | 3542 | -26% | -13% | 22% of 3609 | +25468% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9497 | 9459 | -18% | -48% | 9342 | -30% | -59% | 8974 | -36% | -63% | 18% of 9470 | +102% |
| yes | 3894 | 3886 | -16% | -3% | 3857 | -27% | -15% | 3787 | -31% | -26% | 19% of 3886 | +23679% |
