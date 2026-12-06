# Coin tracker

Updated 2026-12-06 13:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5964 (each once, at first sight)
- Scam filter: 4309 pass, 1655 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1061 | 1053 | -9% | -9% | 1019 | -33% | -32% | 874 | -39% | -46% | 35% of 1057 | +66% |
| jup_trend | 2275 | 2269 | -10% | -1% | 2257 | -16% | -3% | 2153 | -20% | -6% | 11% of 2269 | +40409% |
| soltracker | 2779 | 2762 | -15% | -50% | 2708 | -26% | -59% | 2420 | -39% | -64% | 15% of 2765 | +117% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5964 | 5934 | -12% | -11% | 5837 | -22% | -38% | 5315 | -30% | -51% | 17% of 5941 | +15683% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1655 | 1646 | -5% | -2% | 1612 | -29% | -19% | 1468 | -30% | -31% | 19% of 1647 | +56569% |
| pass | 4309 | 4288 | -15% | -18% | 4225 | -20% | -43% | 3847 | -30% | -52% | 16% of 4294 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3537 | 3514 | -15% | -47% | 3434 | -28% | -59% | 3044 | -40% | -64% | 17% of 3518 | +106% |
| yes | 2427 | 2420 | -7% | -0% | 2403 | -14% | -3% | 2271 | -18% | -6% | 16% of 2423 | +37957% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3675 | 3651 | -13% | -40% | 3566 | -26% | -56% | 3148 | -38% | -61% | 20% of 3658 | +104% |
| yes | 2275 | 2269 | -10% | -1% | 2257 | -16% | -3% | 2153 | -20% | -6% | 11% of 2269 | +40409% |
