# Coin tracker

Updated 2026-12-03 07:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3490 (each once, at first sight)
- Scam filter: 2455 pass, 1035 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 497 | 486 | -3% | -29% | 441 | -44% | -60% | 311 | -46% | -68% | 33% of 490 | +89% |
| jup_trend | 1691 | 1672 | -8% | -0% | 1594 | -11% | -2% | 1412 | -12% | -2% | 8% of 1672 | +57197% |
| soltracker | 1412 | 1395 | -9% | -50% | 1308 | -16% | -60% | 941 | -38% | -62% | 12% of 1395 | +133% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3490 | 3446 | -8% | -6% | 3241 | -16% | -23% | 2590 | -24% | -25% | 13% of 3450 | +28193% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1035 | 1020 | +1% | -1% | 966 | -22% | -6% | 789 | -18% | -6% | 15% of 1020 | +94406% |
| pass | 2455 | 2426 | -12% | -10% | 2275 | -13% | -33% | 1801 | -27% | -36% | 12% of 2430 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1774 | 1753 | -10% | -50% | 1636 | -22% | -61% | 1171 | -41% | -64% | 15% of 1754 | +123% |
| yes | 1716 | 1693 | -6% | -0% | 1605 | -10% | -2% | 1419 | -10% | -2% | 10% of 1696 | +56805% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1799 | 1774 | -8% | -46% | 1647 | -20% | -59% | 1178 | -38% | -62% | 17% of 1778 | +122% |
| yes | 1691 | 1672 | -8% | -0% | 1594 | -11% | -2% | 1412 | -12% | -2% | 8% of 1672 | +57197% |
