# Coin tracker

Updated 2026-12-02 23:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3200 (each once, at first sight)
- Scam filter: 2246 pass, 954 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 436 | 422 | -4% | -29% | 381 | -45% | -62% | 274 | -44% | -66% | 32% of 426 | +92% |
| jup_trend | 1583 | 1565 | -8% | -0% | 1494 | -11% | -2% | 1321 | -11% | -2% | 9% of 1565 | +61023% |
| soltracker | 1280 | 1258 | -11% | -49% | 1151 | -11% | -59% | 833 | -38% | -62% | 12% of 1258 | +135% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3200 | 3147 | -9% | -5% | 2937 | -14% | -18% | 2363 | -23% | -21% | 13% of 3151 | +31102% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 954 | 941 | +0% | -1% | 891 | -20% | -4% | 729 | -17% | -5% | 15% of 941 | +102346% |
| pass | 2246 | 2206 | -13% | -9% | 2046 | -11% | -27% | 1634 | -26% | -35% | 12% of 2210 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1600 | 1568 | -13% | -50% | 1431 | -18% | -60% | 1042 | -40% | -64% | 15% of 1569 | +125% |
| yes | 1600 | 1579 | -6% | -0% | 1506 | -10% | -2% | 1321 | -9% | -1% | 10% of 1582 | +60536% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1617 | 1582 | -11% | -46% | 1443 | -17% | -58% | 1042 | -38% | -62% | 17% of 1586 | +124% |
| yes | 1583 | 1565 | -8% | -0% | 1494 | -11% | -2% | 1321 | -11% | -2% | 9% of 1565 | +61023% |
