# Coin tracker

Updated 2026-12-06 14:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5985 (each once, at first sight)
- Scam filter: 4323 pass, 1662 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1068 | 1057 | -9% | -9% | 1023 | -33% | -32% | 877 | -39% | -47% | 35% of 1061 | +66% |
| jup_trend | 2281 | 2273 | -10% | -1% | 2261 | -16% | -3% | 2156 | -20% | -6% | 11% of 2273 | +40338% |
| soltracker | 2787 | 2776 | -15% | -50% | 2717 | -26% | -60% | 2431 | -39% | -64% | 15% of 2779 | +117% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5985 | 5955 | -12% | -11% | 5852 | -23% | -38% | 5332 | -30% | -51% | 17% of 5962 | +15643% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1662 | 1654 | -5% | -2% | 1616 | -29% | -20% | 1476 | -30% | -33% | 19% of 1655 | +56430% |
| pass | 4323 | 4301 | -15% | -18% | 4236 | -20% | -43% | 3856 | -30% | -52% | 16% of 4307 | +77% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3550 | 3533 | -15% | -47% | 3444 | -28% | -59% | 3059 | -40% | -64% | 17% of 3537 | +106% |
| yes | 2435 | 2422 | -7% | -0% | 2408 | -14% | -3% | 2273 | -18% | -6% | 16% of 2425 | +37878% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3690 | 3668 | -13% | -40% | 3577 | -27% | -56% | 3162 | -38% | -61% | 20% of 3675 | +104% |
| yes | 2281 | 2273 | -10% | -1% | 2261 | -16% | -3% | 2156 | -20% | -6% | 11% of 2273 | +40338% |
