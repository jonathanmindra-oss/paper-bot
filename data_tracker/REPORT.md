# Coin tracker

Updated 2026-12-03 04:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3363 (each once, at first sight)
- Scam filter: 2366 pass, 997 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 476 | 461 | -3% | -28% | 418 | -44% | -57% | 301 | -46% | -68% | 32% of 465 | +88% |
| jup_trend | 1616 | 1611 | -8% | -0% | 1563 | -11% | -2% | 1392 | -12% | -2% | 9% of 1611 | +58331% |
| soltracker | 1376 | 1356 | -10% | -50% | 1245 | -14% | -59% | 915 | -38% | -62% | 12% of 1356 | +135% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3363 | 3323 | -9% | -6% | 3129 | -15% | -21% | 2536 | -24% | -24% | 13% of 3327 | +29199% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 997 | 984 | +0% | -1% | 939 | -21% | -5% | 775 | -18% | -6% | 15% of 984 | +97118% |
| pass | 2366 | 2339 | -13% | -10% | 2190 | -12% | -31% | 1761 | -26% | -35% | 12% of 2343 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1726 | 1698 | -11% | -50% | 1552 | -20% | -61% | 1140 | -41% | -64% | 14% of 1699 | +124% |
| yes | 1637 | 1625 | -6% | -0% | 1577 | -10% | -2% | 1396 | -10% | -2% | 11% of 1628 | +57813% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1747 | 1712 | -9% | -46% | 1566 | -19% | -58% | 1144 | -38% | -62% | 16% of 1716 | +123% |
| yes | 1616 | 1611 | -8% | -0% | 1563 | -11% | -2% | 1392 | -12% | -2% | 9% of 1611 | +58331% |
