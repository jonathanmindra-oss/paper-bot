# Coin tracker

Updated 2026-12-03 06:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3466 (each once, at first sight)
- Scam filter: 2440 pass, 1026 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 491 | 480 | -3% | -28% | 435 | -44% | -58% | 310 | -46% | -68% | 32% of 484 | +90% |
| jup_trend | 1678 | 1624 | -8% | -0% | 1586 | -11% | -2% | 1404 | -12% | -2% | 9% of 1624 | +57486% |
| soltracker | 1406 | 1383 | -8% | -50% | 1297 | -15% | -60% | 928 | -38% | -62% | 12% of 1383 | +134% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3466 | 3381 | -8% | -6% | 3218 | -16% | -23% | 2568 | -24% | -24% | 13% of 3385 | +28394% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1026 | 1005 | +1% | -1% | 961 | -22% | -6% | 784 | -18% | -6% | 15% of 1005 | +94897% |
| pass | 2440 | 2376 | -12% | -10% | 2257 | -13% | -32% | 1784 | -27% | -35% | 12% of 2380 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1765 | 1737 | -10% | -50% | 1619 | -21% | -61% | 1157 | -41% | -64% | 15% of 1738 | +124% |
| yes | 1701 | 1644 | -6% | -0% | 1599 | -10% | -2% | 1411 | -10% | -2% | 11% of 1647 | +57018% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1788 | 1757 | -8% | -46% | 1632 | -20% | -59% | 1164 | -39% | -62% | 17% of 1761 | +123% |
| yes | 1678 | 1624 | -8% | -0% | 1586 | -11% | -2% | 1404 | -12% | -2% | 9% of 1624 | +57486% |
