# Coin tracker

Updated 2026-12-06 19:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6126 (each once, at first sight)
- Scam filter: 4421 pass, 1705 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1112 | 1099 | -9% | -9% | 1056 | -33% | -34% | 918 | -39% | -46% | 35% of 1103 | +67% |
| jup_trend | 2313 | 2304 | -10% | -1% | 2271 | -14% | -3% | 2189 | -20% | -6% | 11% of 2304 | +40163% |
| soltracker | 2860 | 2838 | -15% | -49% | 2771 | -27% | -60% | 2523 | -38% | -64% | 15% of 2841 | +118% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6126 | 6084 | -12% | -11% | 5947 | -22% | -39% | 5493 | -30% | -51% | 17% of 6091 | +15397% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1705 | 1691 | -5% | -2% | 1652 | -29% | -22% | 1517 | -30% | -33% | 19% of 1692 | +55204% |
| pass | 4421 | 4393 | -15% | -19% | 4295 | -19% | -43% | 3976 | -30% | -52% | 16% of 4399 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3657 | 3625 | -16% | -47% | 3525 | -28% | -59% | 3180 | -39% | -64% | 17% of 3629 | +108% |
| yes | 2469 | 2459 | -7% | -0% | 2422 | -14% | -3% | 2313 | -17% | -6% | 16% of 2462 | +37660% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3799 | 3766 | -14% | -40% | 3662 | -27% | -56% | 3290 | -37% | -61% | 20% of 3773 | +104% |
| yes | 2313 | 2304 | -10% | -1% | 2271 | -14% | -3% | 2189 | -20% | -6% | 11% of 2304 | +40163% |
