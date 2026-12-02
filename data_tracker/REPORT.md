# Coin tracker

Updated 2026-12-02 21:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3103 (each once, at first sight)
- Scam filter: 2173 pass, 930 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 413 | 392 | -4% | -29% | 360 | -44% | -60% | 266 | -44% | -66% | 34% of 396 | +72% |
| jup_trend | 1548 | 1528 | -8% | -0% | 1473 | -11% | -2% | 1257 | -12% | -1% | 8% of 1528 | +61890% |
| soltracker | 1236 | 1219 | -10% | -48% | 1095 | -11% | -59% | 807 | -37% | -62% | 12% of 1219 | +129% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3103 | 3047 | -9% | -4% | 2841 | -13% | -15% | 2267 | -23% | -20% | 12% of 3051 | +32146% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 930 | 920 | +1% | -1% | 869 | -19% | -3% | 710 | -17% | -5% | 15% of 920 | +104927% |
| pass | 2173 | 2127 | -13% | -8% | 1972 | -11% | -24% | 1557 | -26% | -33% | 11% of 2131 | +73% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1540 | 1512 | -12% | -50% | 1360 | -18% | -60% | 1005 | -40% | -64% | 14% of 1513 | +119% |
| yes | 1563 | 1535 | -6% | -0% | 1481 | -9% | -2% | 1262 | -10% | -1% | 10% of 1538 | +61556% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1555 | 1519 | -10% | -46% | 1368 | -16% | -58% | 1010 | -38% | -62% | 16% of 1523 | +119% |
| yes | 1548 | 1528 | -8% | -0% | 1473 | -11% | -2% | 1257 | -12% | -1% | 8% of 1528 | +61890% |
