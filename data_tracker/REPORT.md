# Coin tracker

Updated 2026-12-18 03:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 12909 (each once, at first sight)
- Scam filter: 9191 pass, 3718 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3808 | 3805 | -16% | -3% | 3758 | -27% | -14% | 3685 | -31% | -24% | 19% of 3805 | +24300% |
| soltracker | 8098 | 8061 | -19% | -51% | 7939 | -30% | -61% | 7588 | -36% | -65% | 16% of 8068 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 12909 | 12865 | -17% | -38% | 12698 | -29% | -56% | 12279 | -34% | -61% | 18% of 12876 | +7262% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3718 | 3700 | -12% | -28% | 3660 | -39% | -60% | 3520 | -41% | -65% | 23% of 3704 | +24979% |
| pass | 9191 | 9165 | -19% | -40% | 9038 | -25% | -55% | 8759 | -31% | -60% | 16% of 9172 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9348 | 9310 | -20% | -51% | 9181 | -31% | -61% | 8813 | -37% | -65% | 17% of 9318 | +103% |
| yes | 3561 | 3555 | -10% | -1% | 3517 | -21% | -6% | 3466 | -26% | -12% | 22% of 3558 | +25957% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9075 | 9034 | -17% | -48% | 8914 | -29% | -59% | 8568 | -35% | -63% | 18% of 9045 | +103% |
| yes | 3808 | 3805 | -16% | -3% | 3758 | -27% | -14% | 3685 | -31% | -24% | 19% of 3805 | +24300% |
