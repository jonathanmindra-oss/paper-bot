# Coin tracker

Updated 2026-12-06 05:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5784 (each once, at first sight)
- Scam filter: 4185 pass, 1599 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1010 | 994 | -8% | -8% | 945 | -32% | -30% | 841 | -39% | -49% | 35% of 998 | +64% |
| jup_trend | 2247 | 2243 | -10% | -1% | 2219 | -16% | -3% | 2094 | -20% | -7% | 11% of 2243 | +41100% |
| soltracker | 2673 | 2655 | -15% | -49% | 2576 | -25% | -59% | 2310 | -38% | -64% | 14% of 2658 | +118% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5784 | 5749 | -12% | -10% | 5600 | -22% | -37% | 5114 | -30% | -51% | 16% of 5756 | +16343% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1599 | 1590 | -5% | -2% | 1542 | -28% | -17% | 1424 | -30% | -33% | 18% of 1591 | +59128% |
| pass | 4185 | 4159 | -15% | -17% | 4058 | -19% | -42% | 3690 | -30% | -52% | 16% of 4165 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3390 | 3363 | -16% | -47% | 3252 | -27% | -59% | 2913 | -39% | -64% | 17% of 3367 | +107% |
| yes | 2394 | 2386 | -7% | -0% | 2348 | -13% | -3% | 2201 | -18% | -6% | 16% of 2389 | +38844% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3523 | 3492 | -13% | -40% | 3367 | -25% | -56% | 3006 | -37% | -61% | 20% of 3499 | +104% |
| yes | 2247 | 2243 | -10% | -1% | 2219 | -16% | -3% | 2094 | -20% | -7% | 11% of 2243 | +41100% |
