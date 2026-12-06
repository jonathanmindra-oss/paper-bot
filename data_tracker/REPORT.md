# Coin tracker

Updated 2026-12-06 15:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6016 (each once, at first sight)
- Scam filter: 4344 pass, 1672 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1080 | 1064 | -9% | -9% | 1027 | -33% | -32% | 888 | -39% | -47% | 35% of 1068 | +66% |
| jup_trend | 2285 | 2281 | -10% | -1% | 2265 | -16% | -3% | 2164 | -20% | -6% | 11% of 2281 | +40267% |
| soltracker | 2803 | 2784 | -15% | -50% | 2732 | -26% | -60% | 2455 | -38% | -64% | 15% of 2787 | +117% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6016 | 5978 | -12% | -11% | 5875 | -23% | -38% | 5374 | -30% | -51% | 17% of 5985 | +15582% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1672 | 1661 | -5% | -2% | 1629 | -29% | -21% | 1487 | -30% | -33% | 19% of 1662 | +55981% |
| pass | 4344 | 4317 | -15% | -18% | 4246 | -20% | -43% | 3887 | -30% | -52% | 16% of 4323 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3573 | 3546 | -15% | -47% | 3461 | -28% | -59% | 3089 | -39% | -64% | 17% of 3550 | +106% |
| yes | 2443 | 2432 | -7% | -0% | 2414 | -14% | -3% | 2285 | -18% | -6% | 16% of 2435 | +37784% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3717 | 3683 | -13% | -40% | 3596 | -27% | -56% | 3196 | -37% | -61% | 20% of 3690 | +104% |
| yes | 2285 | 2281 | -10% | -1% | 2265 | -16% | -3% | 2164 | -20% | -6% | 11% of 2281 | +40267% |
