# Coin tracker

Updated 2026-12-07 13:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6603 (each once, at first sight)
- Scam filter: 4799 pass, 1804 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1237 | -9% | -6% | 1176 | -33% | -31% | 1055 | -39% | -49% | 35% of 1241 | +66% |
| jup_trend | 2423 | 2420 | -11% | -1% | 2399 | -16% | -3% | 2270 | -18% | -7% | 12% of 2420 | +38023% |
| soltracker | 3104 | 3101 | -15% | -49% | 3074 | -28% | -60% | 2763 | -39% | -64% | 15% of 3104 | +115% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6603 | 6592 | -12% | -12% | 6485 | -24% | -41% | 5938 | -31% | -52% | 18% of 6599 | +14125% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1804 | 1801 | -5% | -2% | 1778 | -31% | -25% | 1648 | -32% | -39% | 20% of 1802 | +51303% |
| pass | 4799 | 4791 | -15% | -19% | 4707 | -21% | -44% | 4290 | -30% | -53% | 17% of 4797 | +77% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4007 | 4002 | -16% | -46% | 3926 | -29% | -59% | 3517 | -39% | -64% | 17% of 4006 | +105% |
| yes | 2596 | 2590 | -7% | -0% | 2559 | -15% | -3% | 2421 | -19% | -6% | 18% of 2593 | +35646% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4166 | 4158 | -13% | -38% | 4072 | -28% | -56% | 3654 | -38% | -61% | 21% of 4165 | +102% |
| yes | 2423 | 2420 | -11% | -1% | 2399 | -16% | -3% | 2270 | -18% | -7% | 12% of 2420 | +38023% |
