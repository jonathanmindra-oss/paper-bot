# Coin tracker

Updated 2026-12-04 16:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4658 (each once, at first sight)
- Scam filter: 3342 pass, 1316 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 782 | 756 | -5% | -9% | 703 | -33% | -38% | 581 | -49% | -68% | 34% of 760 | +73% |
| jup_trend | 1953 | 1942 | -10% | -1% | 1921 | -14% | -3% | 1758 | -16% | -4% | 10% of 1942 | +47469% |
| soltracker | 2049 | 2019 | -12% | -50% | 1946 | -20% | -59% | 1560 | -38% | -64% | 13% of 2020 | +131% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4658 | 4593 | -10% | -7% | 4450 | -18% | -32% | 3785 | -29% | -45% | 15% of 4598 | +20557% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1316 | 1299 | -4% | -1% | 1261 | -26% | -10% | 1124 | -28% | -21% | 16% of 1299 | +72338% |
| pass | 3342 | 3294 | -13% | -12% | 3189 | -15% | -38% | 2661 | -29% | -50% | 14% of 3299 | +82% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2595 | 2550 | -13% | -48% | 2443 | -24% | -60% | 1974 | -41% | -65% | 15% of 2552 | +119% |
| yes | 2063 | 2043 | -7% | -0% | 2007 | -12% | -2% | 1811 | -15% | -4% | 14% of 2046 | +45436% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2691 | 2637 | -11% | -42% | 2515 | -21% | -57% | 2027 | -40% | -63% | 18% of 2642 | +116% |
| yes | 1953 | 1942 | -10% | -1% | 1921 | -14% | -3% | 1758 | -16% | -4% | 10% of 1942 | +47469% |
