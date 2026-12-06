# Coin tracker

Updated 2026-12-06 14:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5982 (each once, at first sight)
- Scam filter: 4320 pass, 1662 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1066 | 1056 | -9% | -9% | 1022 | -33% | -32% | 876 | -39% | -46% | 35% of 1060 | +66% |
| jup_trend | 2280 | 2273 | -10% | -1% | 2260 | -16% | -3% | 2156 | -20% | -6% | 11% of 2273 | +40356% |
| soltracker | 2787 | 2770 | -15% | -50% | 2717 | -26% | -60% | 2431 | -39% | -64% | 15% of 2773 | +117% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5982 | 5948 | -12% | -11% | 5850 | -23% | -38% | 5331 | -30% | -51% | 17% of 5955 | +15648% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1662 | 1652 | -5% | -2% | 1616 | -29% | -20% | 1475 | -30% | -33% | 19% of 1653 | +56430% |
| pass | 4320 | 4296 | -15% | -18% | 4234 | -20% | -43% | 3856 | -30% | -52% | 16% of 4302 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3548 | 3526 | -15% | -47% | 3443 | -28% | -59% | 3058 | -40% | -64% | 17% of 3530 | +106% |
| yes | 2434 | 2422 | -7% | -0% | 2407 | -14% | -3% | 2273 | -18% | -6% | 16% of 2425 | +37894% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3688 | 3661 | -13% | -40% | 3576 | -27% | -56% | 3161 | -38% | -61% | 20% of 3668 | +104% |
| yes | 2280 | 2273 | -10% | -1% | 2260 | -16% | -3% | 2156 | -20% | -6% | 11% of 2273 | +40356% |
