# Coin tracker

Updated 2026-12-02 22:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3133 (each once, at first sight)
- Scam filter: 2194 pass, 939 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 422 | 402 | -5% | -30% | 365 | -44% | -62% | 269 | -44% | -66% | 33% of 406 | +92% |
| jup_trend | 1563 | 1543 | -8% | -0% | 1485 | -11% | -2% | 1275 | -12% | -1% | 8% of 1543 | +61390% |
| soltracker | 1245 | 1224 | -10% | -48% | 1119 | -11% | -59% | 820 | -38% | -62% | 12% of 1224 | +134% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3133 | 3076 | -9% | -4% | 2881 | -14% | -16% | 2300 | -24% | -21% | 12% of 3080 | +31703% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 939 | 925 | +1% | -1% | 879 | -20% | -3% | 720 | -17% | -5% | 15% of 925 | +103742% |
| pass | 2194 | 2151 | -13% | -8% | 2002 | -11% | -25% | 1580 | -27% | -34% | 11% of 2155 | +73% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1553 | 1524 | -12% | -50% | 1386 | -18% | -60% | 1021 | -40% | -64% | 15% of 1525 | +123% |
| yes | 1580 | 1552 | -6% | -0% | 1495 | -9% | -2% | 1279 | -10% | -1% | 10% of 1555 | +60980% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1570 | 1533 | -10% | -46% | 1396 | -17% | -58% | 1025 | -38% | -62% | 17% of 1537 | +123% |
| yes | 1563 | 1543 | -8% | -0% | 1485 | -11% | -2% | 1275 | -12% | -1% | 8% of 1543 | +61390% |
