# Coin tracker

Updated 2026-12-08 11:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7098 (each once, at first sight)
- Scam filter: 5193 pass, 1905 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1230 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2566 | 2562 | -12% | -1% | 2545 | -18% | -4% | 2414 | -20% | -8% | 13% of 2562 | +35846% |
| soltracker | 3464 | 3453 | -16% | -48% | 3386 | -29% | -59% | 3100 | -40% | -64% | 15% of 3456 | +111% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7098 | 7079 | -13% | -15% | 6995 | -25% | -43% | 6578 | -31% | -52% | 18% of 7086 | +13101% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1905 | 1903 | -6% | -3% | 1886 | -32% | -28% | 1797 | -32% | -45% | 21% of 1904 | +48371% |
| pass | 5193 | 5176 | -16% | -22% | 5109 | -22% | -46% | 4781 | -31% | -53% | 17% of 5182 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4411 | 4397 | -17% | -46% | 4325 | -30% | -58% | 3992 | -39% | -64% | 17% of 4401 | +101% |
| yes | 2687 | 2682 | -7% | -0% | 2670 | -16% | -3% | 2586 | -20% | -7% | 19% of 2685 | +34168% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4518 | 4503 | -14% | -38% | 4436 | -28% | -55% | 4150 | -38% | -61% | 20% of 4510 | +98% |
| yes | 2566 | 2562 | -12% | -1% | 2545 | -18% | -4% | 2414 | -20% | -8% | 13% of 2562 | +35846% |
