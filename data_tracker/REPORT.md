# Coin tracker

Updated 2026-12-03 00:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3226 (each once, at first sight)
- Scam filter: 2265 pass, 961 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 441 | 428 | -2% | -29% | 384 | -45% | -62% | 276 | -44% | -66% | 32% of 432 | +92% |
| jup_trend | 1588 | 1575 | -8% | -0% | 1499 | -11% | -2% | 1329 | -11% | -2% | 9% of 1575 | +60819% |
| soltracker | 1297 | 1270 | -11% | -49% | 1166 | -11% | -59% | 845 | -38% | -62% | 12% of 1270 | +135% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3226 | 3175 | -9% | -5% | 2959 | -14% | -18% | 2384 | -23% | -22% | 13% of 3179 | +30871% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 961 | 949 | -0% | -1% | 896 | -20% | -4% | 733 | -17% | -5% | 15% of 949 | +101775% |
| pass | 2265 | 2226 | -13% | -9% | 2063 | -11% | -28% | 1651 | -26% | -35% | 12% of 2230 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1624 | 1585 | -12% | -50% | 1446 | -18% | -60% | 1053 | -41% | -64% | 15% of 1586 | +125% |
| yes | 1602 | 1590 | -6% | -0% | 1513 | -10% | -2% | 1331 | -9% | -1% | 10% of 1593 | +60256% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1638 | 1600 | -10% | -46% | 1460 | -17% | -58% | 1055 | -38% | -62% | 17% of 1604 | +124% |
| yes | 1588 | 1575 | -8% | -0% | 1499 | -11% | -2% | 1329 | -11% | -2% | 9% of 1575 | +60819% |
