# Coin tracker

Updated 2026-12-01 23:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2343 (each once, at first sight)
- Scam filter: 1618 pass, 725 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 275 | 269 | -19% | -25% | 225 | -45% | -51% | 129 | -50% | -68% | 28% of 271 | +55% |
| jup_trend | 1305 | 1273 | -7% | -0% | 1191 | -10% | -1% | 920 | -7% | -0% | 5% of 1273 | +76529% |
| soltracker | 828 | 815 | -20% | -46% | 729 | -37% | -59% | 454 | -38% | -61% | 11% of 815 | +68% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2343 | 2293 | -12% | -2% | 2088 | -22% | -8% | 1468 | -19% | -9% | 10% of 2295 | +43680% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 725 | 718 | -5% | -0% | 668 | -16% | -2% | 497 | -14% | -1% | 12% of 718 | +136461% |
| pass | 1618 | 1575 | -16% | -6% | 1420 | -25% | -14% | 971 | -22% | -17% | 9% of 1577 | +35% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1037 | 1016 | -22% | -47% | 896 | -39% | -60% | 543 | -41% | -63% | 13% of 1017 | +68% |
| yes | 1306 | 1277 | -5% | -0% | 1192 | -9% | -1% | 925 | -6% | -0% | 7% of 1278 | +76463% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1038 | 1020 | -19% | -43% | 897 | -37% | -58% | 548 | -40% | -61% | 15% of 1022 | +66% |
| yes | 1305 | 1273 | -7% | -0% | 1191 | -10% | -1% | 920 | -7% | -0% | 5% of 1273 | +76529% |
