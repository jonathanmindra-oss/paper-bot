# Coin tracker

Updated 2026-12-02 23:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3174 (each once, at first sight)
- Scam filter: 2226 pass, 948 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 429 | 415 | -4% | -29% | 375 | -45% | -63% | 273 | -44% | -66% | 33% of 419 | +92% |
| jup_trend | 1573 | 1561 | -8% | -0% | 1490 | -11% | -2% | 1305 | -13% | -2% | 9% of 1561 | +61187% |
| soltracker | 1270 | 1245 | -11% | -49% | 1140 | -12% | -59% | 828 | -38% | -62% | 12% of 1245 | +132% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3174 | 3126 | -9% | -4% | 2916 | -14% | -17% | 2341 | -24% | -21% | 13% of 3130 | +31324% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 948 | 938 | +0% | -1% | 887 | -20% | -4% | 725 | -17% | -5% | 15% of 938 | +102807% |
| pass | 2226 | 2188 | -13% | -9% | 2029 | -11% | -26% | 1616 | -27% | -35% | 12% of 2192 | +75% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1583 | 1551 | -13% | -50% | 1415 | -18% | -60% | 1036 | -40% | -64% | 15% of 1552 | +123% |
| yes | 1591 | 1575 | -6% | -0% | 1501 | -9% | -2% | 1305 | -11% | -1% | 10% of 1578 | +60738% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1601 | 1565 | -10% | -46% | 1426 | -17% | -58% | 1036 | -38% | -62% | 17% of 1569 | +122% |
| yes | 1573 | 1561 | -8% | -0% | 1490 | -11% | -2% | 1305 | -13% | -2% | 9% of 1561 | +61187% |
