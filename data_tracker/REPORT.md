# Coin tracker

Updated 2026-12-07 12:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6599 (each once, at first sight)
- Scam filter: 4797 pass, 1802 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1241 | 1230 | -9% | -6% | 1170 | -33% | -32% | 1045 | -39% | -50% | 35% of 1234 | +66% |
| jup_trend | 2420 | 2414 | -11% | -1% | 2399 | -16% | -3% | 2268 | -18% | -7% | 12% of 2414 | +38023% |
| soltracker | 3104 | 3099 | -15% | -49% | 3055 | -28% | -60% | 2754 | -39% | -64% | 15% of 3102 | +115% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6599 | 6577 | -12% | -12% | 6460 | -24% | -41% | 5917 | -30% | -52% | 18% of 6584 | +14180% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1802 | 1797 | -5% | -2% | 1775 | -31% | -25% | 1640 | -32% | -39% | 20% of 1798 | +51389% |
| pass | 4797 | 4780 | -15% | -19% | 4685 | -21% | -45% | 4277 | -30% | -53% | 17% of 4786 | +77% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4006 | 3991 | -16% | -46% | 3904 | -29% | -59% | 3498 | -39% | -64% | 17% of 3995 | +105% |
| yes | 2593 | 2586 | -7% | -0% | 2556 | -15% | -3% | 2419 | -18% | -6% | 18% of 2589 | +35688% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4165 | 4149 | -13% | -38% | 4047 | -28% | -56% | 3635 | -38% | -61% | 21% of 4156 | +102% |
| yes | 2420 | 2414 | -11% | -1% | 2399 | -16% | -3% | 2268 | -18% | -7% | 12% of 2414 | +38023% |
