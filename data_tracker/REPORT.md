# Coin tracker

Updated 2026-12-03 04:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3364 (each once, at first sight)
- Scam filter: 2367 pass, 997 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 477 | 462 | -3% | -28% | 420 | -44% | -57% | 301 | -46% | -68% | 32% of 466 | +88% |
| jup_trend | 1616 | 1614 | -8% | -0% | 1565 | -11% | -2% | 1393 | -12% | -2% | 8% of 1614 | +58257% |
| soltracker | 1376 | 1356 | -10% | -50% | 1245 | -14% | -59% | 918 | -38% | -62% | 12% of 1356 | +135% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3364 | 3327 | -9% | -6% | 3132 | -15% | -21% | 2540 | -24% | -24% | 13% of 3331 | +29171% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 997 | 985 | +0% | -1% | 939 | -21% | -5% | 777 | -18% | -6% | 15% of 985 | +97118% |
| pass | 2367 | 2342 | -13% | -10% | 2193 | -12% | -31% | 1763 | -26% | -35% | 12% of 2346 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1727 | 1699 | -11% | -50% | 1553 | -20% | -61% | 1143 | -41% | -64% | 15% of 1700 | +124% |
| yes | 1637 | 1628 | -6% | -0% | 1579 | -10% | -2% | 1397 | -10% | -2% | 11% of 1631 | +57740% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1748 | 1713 | -9% | -46% | 1567 | -19% | -58% | 1147 | -38% | -62% | 16% of 1717 | +123% |
| yes | 1616 | 1614 | -8% | -0% | 1565 | -11% | -2% | 1393 | -12% | -2% | 8% of 1614 | +58257% |
