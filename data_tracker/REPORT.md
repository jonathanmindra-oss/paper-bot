# Coin tracker

Updated 2026-12-07 11:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6586 (each once, at first sight)
- Scam filter: 4787 pass, 1799 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1235 | 1220 | -9% | -6% | 1161 | -33% | -32% | 1040 | -40% | -50% | 36% of 1224 | +66% |
| jup_trend | 2415 | 2411 | -11% | -1% | 2396 | -16% | -3% | 2267 | -20% | -7% | 12% of 2411 | +38070% |
| soltracker | 3102 | 3099 | -15% | -49% | 3038 | -28% | -60% | 2748 | -39% | -64% | 15% of 3102 | +115% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6586 | 6565 | -12% | -12% | 6432 | -24% | -41% | 5905 | -31% | -52% | 18% of 6572 | +14241% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1799 | 1790 | -5% | -2% | 1770 | -31% | -25% | 1637 | -32% | -39% | 20% of 1791 | +51534% |
| pass | 4787 | 4775 | -15% | -19% | 4662 | -21% | -45% | 4268 | -31% | -53% | 17% of 4781 | +77% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3997 | 3984 | -16% | -46% | 3881 | -29% | -59% | 3487 | -40% | -64% | 17% of 3988 | +105% |
| yes | 2589 | 2581 | -7% | -0% | 2551 | -15% | -3% | 2418 | -19% | -6% | 18% of 2584 | +35758% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4157 | 4140 | -13% | -38% | 4022 | -28% | -56% | 3624 | -38% | -61% | 21% of 4147 | +102% |
| yes | 2415 | 2411 | -11% | -1% | 2396 | -16% | -3% | 2267 | -20% | -7% | 12% of 2411 | +38070% |
