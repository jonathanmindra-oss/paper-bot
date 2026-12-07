# Coin tracker

Updated 2026-12-07 01:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6333 (each once, at first sight)
- Scam filter: 4579 pass, 1754 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1137 | 1130 | -9% | -10% | 1112 | -34% | -36% | 969 | -39% | -49% | 35% of 1134 | +69% |
| jup_trend | 2372 | 2365 | -10% | -1% | 2318 | -15% | -3% | 2234 | -20% | -6% | 12% of 2365 | +39350% |
| soltracker | 2987 | 2955 | -15% | -49% | 2865 | -27% | -60% | 2630 | -39% | -64% | 15% of 2958 | +117% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6333 | 6287 | -12% | -13% | 6134 | -23% | -41% | 5691 | -31% | -51% | 17% of 6294 | +14929% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1754 | 1742 | -5% | -2% | 1708 | -30% | -24% | 1571 | -31% | -35% | 20% of 1743 | +53398% |
| pass | 4579 | 4545 | -15% | -20% | 4426 | -20% | -45% | 4120 | -31% | -53% | 16% of 4551 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3812 | 3777 | -16% | -47% | 3662 | -28% | -59% | 3321 | -40% | -64% | 17% of 3781 | +107% |
| yes | 2521 | 2510 | -7% | -0% | 2472 | -15% | -3% | 2370 | -18% | -6% | 17% of 2513 | +36900% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3947 | 3908 | -14% | -40% | 3802 | -28% | -56% | 3443 | -38% | -61% | 20% of 3915 | +103% |
| yes | 2372 | 2365 | -10% | -1% | 2318 | -15% | -3% | 2234 | -20% | -6% | 12% of 2365 | +39350% |
