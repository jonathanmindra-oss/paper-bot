# Coin tracker

Updated 2026-12-06 15:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6018 (each once, at first sight)
- Scam filter: 4345 pass, 1673 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1081 | 1065 | -9% | -9% | 1028 | -33% | -32% | 888 | -39% | -47% | 35% of 1069 | +66% |
| jup_trend | 2286 | 2282 | -10% | -1% | 2265 | -16% | -3% | 2164 | -20% | -6% | 11% of 2282 | +40267% |
| soltracker | 2803 | 2784 | -15% | -50% | 2732 | -26% | -60% | 2455 | -38% | -64% | 15% of 2787 | +117% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6018 | 5980 | -12% | -11% | 5876 | -23% | -39% | 5374 | -30% | -51% | 17% of 5987 | +15580% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1673 | 1661 | -5% | -2% | 1629 | -29% | -21% | 1487 | -30% | -33% | 19% of 1662 | +55981% |
| pass | 4345 | 4319 | -15% | -19% | 4247 | -20% | -43% | 3887 | -30% | -52% | 16% of 4325 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3575 | 3548 | -15% | -47% | 3461 | -28% | -59% | 3089 | -39% | -64% | 17% of 3552 | +106% |
| yes | 2443 | 2432 | -7% | -0% | 2415 | -14% | -3% | 2285 | -18% | -6% | 16% of 2435 | +37769% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3718 | 3684 | -13% | -40% | 3597 | -27% | -56% | 3196 | -37% | -61% | 20% of 3691 | +104% |
| yes | 2286 | 2282 | -10% | -1% | 2265 | -16% | -3% | 2164 | -20% | -6% | 11% of 2282 | +40267% |
