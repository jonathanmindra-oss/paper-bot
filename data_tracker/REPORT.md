# Coin tracker

Updated 2026-12-02 22:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3131 (each once, at first sight)
- Scam filter: 2193 pass, 938 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 420 | 402 | -5% | -30% | 365 | -44% | -62% | 269 | -44% | -66% | 33% of 406 | +92% |
| jup_trend | 1562 | 1540 | -8% | -0% | 1485 | -11% | -2% | 1273 | -12% | -1% | 8% of 1540 | +61390% |
| soltracker | 1245 | 1224 | -10% | -48% | 1119 | -11% | -59% | 815 | -38% | -62% | 12% of 1224 | +134% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3131 | 3073 | -9% | -4% | 2881 | -14% | -16% | 2293 | -23% | -20% | 12% of 3077 | +31703% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 938 | 925 | +1% | -1% | 879 | -20% | -3% | 718 | -17% | -5% | 15% of 925 | +103742% |
| pass | 2193 | 2148 | -13% | -8% | 2002 | -11% | -25% | 1575 | -26% | -33% | 11% of 2152 | +73% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1552 | 1522 | -12% | -50% | 1386 | -18% | -60% | 1016 | -40% | -64% | 15% of 1523 | +123% |
| yes | 1579 | 1551 | -6% | -0% | 1495 | -9% | -2% | 1277 | -10% | -1% | 10% of 1554 | +60980% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1569 | 1533 | -10% | -46% | 1396 | -17% | -58% | 1020 | -38% | -62% | 16% of 1537 | +123% |
| yes | 1562 | 1540 | -8% | -0% | 1485 | -11% | -2% | 1273 | -12% | -1% | 8% of 1540 | +61390% |
