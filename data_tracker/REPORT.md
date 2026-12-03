# Coin tracker

Updated 2026-12-03 04:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3351 (each once, at first sight)
- Scam filter: 2360 pass, 991 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 474 | 460 | -3% | -28% | 415 | -44% | -57% | 300 | -46% | -68% | 32% of 464 | +88% |
| jup_trend | 1616 | 1610 | -8% | -0% | 1561 | -11% | -2% | 1388 | -12% | -2% | 9% of 1610 | +58406% |
| soltracker | 1366 | 1343 | -10% | -50% | 1245 | -14% | -59% | 915 | -38% | -62% | 12% of 1343 | +135% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3351 | 3308 | -9% | -6% | 3126 | -15% | -21% | 2531 | -24% | -24% | 13% of 3312 | +29227% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 991 | 981 | +0% | -1% | 938 | -21% | -5% | 771 | -18% | -6% | 15% of 981 | +97222% |
| pass | 2360 | 2327 | -13% | -10% | 2188 | -12% | -31% | 1760 | -26% | -35% | 12% of 2331 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1715 | 1684 | -11% | -50% | 1551 | -20% | -61% | 1140 | -41% | -64% | 15% of 1685 | +124% |
| yes | 1636 | 1624 | -6% | -0% | 1575 | -10% | -2% | 1391 | -10% | -2% | 11% of 1627 | +57887% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1735 | 1698 | -9% | -46% | 1565 | -19% | -58% | 1143 | -38% | -62% | 17% of 1702 | +123% |
| yes | 1616 | 1610 | -8% | -0% | 1561 | -11% | -2% | 1388 | -12% | -2% | 9% of 1610 | +58406% |
