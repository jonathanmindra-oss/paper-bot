# Coin tracker

Updated 2026-12-02 00:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2383 (each once, at first sight)
- Scam filter: 1651 pass, 732 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 277 | 273 | -20% | -25% | 234 | -42% | -51% | 130 | -49% | -68% | 29% of 275 | +59% |
| jup_trend | 1327 | 1305 | -8% | -0% | 1212 | -11% | -1% | 942 | -7% | -0% | 6% of 1305 | +75203% |
| soltracker | 845 | 828 | -20% | -46% | 750 | -34% | -59% | 477 | -38% | -61% | 11% of 828 | +71% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2383 | 2341 | -13% | -2% | 2137 | -21% | -8% | 1514 | -19% | -9% | 10% of 2343 | +42681% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 732 | 725 | -5% | -0% | 683 | -15% | -2% | 506 | -14% | -2% | 12% of 725 | +133465% |
| pass | 1651 | 1616 | -16% | -6% | 1454 | -24% | -15% | 1008 | -22% | -18% | 9% of 1618 | +37% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1054 | 1036 | -23% | -48% | 925 | -37% | -60% | 567 | -41% | -63% | 14% of 1037 | +71% |
| yes | 1329 | 1305 | -5% | -0% | 1212 | -9% | -1% | 947 | -6% | -0% | 7% of 1306 | +75202% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1056 | 1036 | -19% | -43% | 925 | -35% | -58% | 572 | -39% | -61% | 15% of 1038 | +69% |
| yes | 1327 | 1305 | -8% | -0% | 1212 | -11% | -1% | 942 | -7% | -0% | 6% of 1305 | +75203% |
