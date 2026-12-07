# Coin tracker

Updated 2026-12-07 11:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6597 (each once, at first sight)
- Scam filter: 4795 pass, 1802 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1240 | 1227 | -9% | -6% | 1168 | -33% | -32% | 1045 | -39% | -50% | 35% of 1231 | +66% |
| jup_trend | 2419 | 2414 | -11% | -1% | 2399 | -16% | -3% | 2268 | -18% | -7% | 12% of 2414 | +38023% |
| soltracker | 3104 | 3099 | -15% | -49% | 3055 | -28% | -60% | 2751 | -39% | -64% | 15% of 3102 | +115% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6597 | 6574 | -12% | -12% | 6458 | -24% | -41% | 5914 | -30% | -52% | 18% of 6581 | +14184% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1802 | 1795 | -5% | -2% | 1775 | -31% | -25% | 1639 | -32% | -39% | 20% of 1796 | +51389% |
| pass | 4795 | 4779 | -15% | -19% | 4683 | -21% | -45% | 4275 | -30% | -53% | 17% of 4785 | +77% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4005 | 3988 | -16% | -46% | 3902 | -29% | -59% | 3495 | -39% | -64% | 17% of 3992 | +105% |
| yes | 2592 | 2586 | -7% | -0% | 2556 | -15% | -3% | 2419 | -18% | -6% | 18% of 2589 | +35688% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4164 | 4146 | -13% | -38% | 4045 | -28% | -56% | 3632 | -38% | -61% | 21% of 4153 | +102% |
| yes | 2419 | 2414 | -11% | -1% | 2399 | -16% | -3% | 2268 | -18% | -7% | 12% of 2414 | +38023% |
