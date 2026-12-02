# Coin tracker

Updated 2026-12-02 23:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3157 (each once, at first sight)
- Scam filter: 2216 pass, 941 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 429 | 411 | -4% | -29% | 371 | -45% | -63% | 270 | -44% | -66% | 33% of 415 | +93% |
| jup_trend | 1568 | 1555 | -8% | -0% | 1489 | -10% | -2% | 1286 | -12% | -2% | 8% of 1555 | +61226% |
| soltracker | 1258 | 1236 | -11% | -49% | 1133 | -12% | -59% | 820 | -38% | -62% | 12% of 1236 | +133% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3157 | 3108 | -9% | -4% | 2904 | -14% | -17% | 2311 | -24% | -20% | 12% of 3112 | +31453% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 941 | 932 | +0% | -1% | 884 | -20% | -4% | 721 | -17% | -5% | 15% of 932 | +103156% |
| pass | 2216 | 2176 | -13% | -8% | 2020 | -11% | -25% | 1590 | -27% | -34% | 11% of 2180 | +74% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1571 | 1540 | -13% | -50% | 1405 | -18% | -60% | 1024 | -40% | -64% | 15% of 1541 | +124% |
| yes | 1586 | 1568 | -6% | -0% | 1499 | -9% | -2% | 1287 | -10% | -1% | 10% of 1571 | +60817% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1589 | 1553 | -10% | -46% | 1415 | -17% | -58% | 1025 | -38% | -62% | 17% of 1557 | +122% |
| yes | 1568 | 1555 | -8% | -0% | 1489 | -10% | -2% | 1286 | -12% | -2% | 8% of 1555 | +61226% |
