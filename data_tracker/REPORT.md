# Coin tracker

Updated 2026-12-07 11:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6589 (each once, at first sight)
- Scam filter: 4789 pass, 1800 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1236 | 1221 | -9% | -6% | 1162 | -33% | -32% | 1042 | -40% | -50% | 36% of 1225 | +66% |
| jup_trend | 2415 | 2411 | -11% | -1% | 2396 | -16% | -3% | 2267 | -20% | -7% | 12% of 2411 | +38070% |
| soltracker | 3104 | 3099 | -15% | -49% | 3045 | -28% | -60% | 2751 | -39% | -64% | 15% of 3102 | +115% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6589 | 6566 | -12% | -12% | 6440 | -24% | -41% | 5910 | -31% | -52% | 18% of 6573 | +14224% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1800 | 1790 | -5% | -2% | 1772 | -31% | -25% | 1639 | -32% | -39% | 20% of 1791 | +51476% |
| pass | 4789 | 4776 | -15% | -19% | 4668 | -21% | -45% | 4271 | -31% | -53% | 17% of 4782 | +77% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4000 | 3984 | -16% | -46% | 3889 | -29% | -59% | 3492 | -40% | -64% | 17% of 3988 | +105% |
| yes | 2589 | 2582 | -7% | -0% | 2551 | -15% | -3% | 2418 | -19% | -6% | 18% of 2585 | +35758% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4160 | 4141 | -13% | -38% | 4030 | -28% | -56% | 3629 | -38% | -61% | 21% of 4148 | +102% |
| yes | 2415 | 2411 | -11% | -1% | 2396 | -16% | -3% | 2267 | -20% | -7% | 12% of 2411 | +38070% |
