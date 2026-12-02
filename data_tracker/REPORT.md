# Coin tracker

Updated 2026-12-02 21:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3080 (each once, at first sight)
- Scam filter: 2155 pass, 925 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 406 | 392 | -4% | -29% | 360 | -44% | -60% | 263 | -44% | -66% | 33% of 396 | +72% |
| jup_trend | 1543 | 1526 | -8% | -0% | 1470 | -11% | -2% | 1254 | -12% | -1% | 8% of 1526 | +62016% |
| soltracker | 1224 | 1205 | -9% | -48% | 1095 | -11% | -59% | 807 | -37% | -62% | 12% of 1205 | +129% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3080 | 3031 | -9% | -4% | 2838 | -13% | -15% | 2261 | -23% | -20% | 12% of 3035 | +32180% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 925 | 913 | +1% | -1% | 869 | -19% | -3% | 709 | -16% | -5% | 15% of 913 | +104927% |
| pass | 2155 | 2118 | -13% | -8% | 1969 | -11% | -24% | 1552 | -26% | -34% | 11% of 2122 | +73% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1525 | 1497 | -12% | -49% | 1359 | -18% | -60% | 1004 | -40% | -64% | 14% of 1498 | +119% |
| yes | 1555 | 1534 | -6% | -0% | 1479 | -9% | -2% | 1257 | -10% | -1% | 10% of 1537 | +61639% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1537 | 1505 | -10% | -45% | 1368 | -16% | -58% | 1007 | -37% | -62% | 16% of 1509 | +119% |
| yes | 1543 | 1526 | -8% | -0% | 1470 | -11% | -2% | 1254 | -12% | -1% | 8% of 1526 | +62016% |
