# Coin tracker

Updated 2026-12-07 12:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6603 (each once, at first sight)
- Scam filter: 4799 pass, 1804 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1235 | -9% | -6% | 1176 | -33% | -31% | 1053 | -40% | -50% | 35% of 1239 | +66% |
| jup_trend | 2423 | 2418 | -11% | -1% | 2399 | -16% | -3% | 2269 | -18% | -7% | 12% of 2418 | +38023% |
| soltracker | 3104 | 3101 | -15% | -49% | 3062 | -28% | -60% | 2763 | -39% | -64% | 15% of 3104 | +115% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6603 | 6588 | -12% | -12% | 6473 | -24% | -41% | 5935 | -31% | -52% | 18% of 6595 | +14151% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1804 | 1800 | -5% | -2% | 1775 | -31% | -25% | 1646 | -32% | -40% | 20% of 1801 | +51389% |
| pass | 4799 | 4788 | -15% | -19% | 4698 | -21% | -44% | 4289 | -30% | -53% | 17% of 4794 | +77% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4007 | 4001 | -16% | -46% | 3914 | -29% | -59% | 3515 | -39% | -64% | 17% of 4005 | +105% |
| yes | 2596 | 2587 | -7% | -0% | 2559 | -15% | -3% | 2420 | -18% | -6% | 18% of 2590 | +35646% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4166 | 4156 | -13% | -38% | 4060 | -28% | -56% | 3652 | -38% | -61% | 21% of 4163 | +102% |
| yes | 2423 | 2418 | -11% | -1% | 2399 | -16% | -3% | 2269 | -18% | -7% | 12% of 2418 | +38023% |
