# Coin tracker

Updated 2026-12-07 04:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6402 (each once, at first sight)
- Scam filter: 4635 pass, 1767 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1151 | 1140 | -9% | -9% | 1119 | -34% | -36% | 1000 | -39% | -49% | 35% of 1144 | +68% |
| jup_trend | 2388 | 2380 | -11% | -1% | 2335 | -15% | -3% | 2244 | -20% | -6% | 12% of 2380 | +39064% |
| soltracker | 3026 | 3003 | -15% | -49% | 2905 | -27% | -60% | 2656 | -39% | -64% | 15% of 3006 | +117% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6402 | 6360 | -13% | -13% | 6196 | -23% | -41% | 5756 | -31% | -51% | 17% of 6367 | +14781% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1767 | 1758 | -5% | -2% | 1727 | -30% | -24% | 1593 | -31% | -36% | 20% of 1759 | +52813% |
| pass | 4635 | 4602 | -15% | -20% | 4469 | -20% | -45% | 4163 | -31% | -53% | 16% of 4608 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3862 | 3833 | -16% | -47% | 3709 | -28% | -59% | 3367 | -40% | -64% | 17% of 3837 | +107% |
| yes | 2540 | 2527 | -7% | -0% | 2487 | -15% | -3% | 2389 | -18% | -6% | 17% of 2530 | +36677% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4000 | 3966 | -14% | -40% | 3847 | -28% | -56% | 3498 | -38% | -61% | 20% of 3973 | +103% |
| yes | 2388 | 2380 | -11% | -1% | 2335 | -15% | -3% | 2244 | -20% | -6% | 12% of 2380 | +39064% |
