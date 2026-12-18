# Coin tracker

Updated 2026-12-18 22:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 13398 (each once, at first sight)
- Scam filter: 9508 pass, 3890 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3888 | 3883 | -16% | -3% | 3854 | -27% | -15% | 3778 | -31% | -26% | 19% of 3883 | +23698% |
| soltracker | 8514 | 8478 | -19% | -51% | 8356 | -31% | -61% | 7966 | -36% | -65% | 16% of 8485 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 13398 | 13353 | -17% | -38% | 13206 | -29% | -56% | 12745 | -34% | -61% | 18% of 13364 | +6986% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3890 | 3873 | -12% | -29% | 3816 | -39% | -60% | 3669 | -41% | -65% | 23% of 3877 | +23961% |
| pass | 9508 | 9480 | -19% | -40% | 9390 | -25% | -55% | 9076 | -32% | -60% | 16% of 9487 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9787 | 9750 | -20% | -51% | 9623 | -32% | -61% | 9211 | -38% | -65% | 17% of 9758 | +102% |
| yes | 3611 | 3603 | -9% | -1% | 3583 | -22% | -6% | 3534 | -26% | -13% | 22% of 3606 | +25482% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9484 | 9444 | -18% | -48% | 9326 | -30% | -59% | 8941 | -36% | -63% | 18% of 9455 | +102% |
| yes | 3888 | 3883 | -16% | -3% | 3854 | -27% | -15% | 3778 | -31% | -26% | 19% of 3883 | +23698% |
