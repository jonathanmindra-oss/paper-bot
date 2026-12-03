# Coin tracker

Updated 2026-12-03 04:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3368 (each once, at first sight)
- Scam filter: 2371 pass, 997 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 480 | 467 | -2% | -28% | 422 | -44% | -57% | 302 | -46% | -68% | 32% of 471 | +88% |
| jup_trend | 1617 | 1615 | -8% | -0% | 1565 | -11% | -2% | 1394 | -12% | -2% | 8% of 1615 | +58257% |
| soltracker | 1376 | 1356 | -10% | -50% | 1258 | -14% | -59% | 918 | -38% | -62% | 12% of 1356 | +135% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3368 | 3333 | -9% | -6% | 3147 | -15% | -21% | 2542 | -24% | -24% | 13% of 3337 | +29033% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 997 | 988 | +1% | -1% | 941 | -22% | -5% | 777 | -18% | -6% | 15% of 988 | +96912% |
| pass | 2371 | 2345 | -13% | -10% | 2206 | -12% | -31% | 1765 | -26% | -35% | 12% of 2349 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1729 | 1702 | -11% | -50% | 1568 | -21% | -61% | 1143 | -41% | -64% | 15% of 1703 | +124% |
| yes | 1639 | 1631 | -6% | -0% | 1579 | -10% | -2% | 1399 | -10% | -2% | 11% of 1634 | +57740% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1751 | 1718 | -9% | -46% | 1582 | -19% | -58% | 1148 | -38% | -62% | 17% of 1722 | +123% |
| yes | 1617 | 1615 | -8% | -0% | 1565 | -11% | -2% | 1394 | -12% | -2% | 8% of 1615 | +58257% |
