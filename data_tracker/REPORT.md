# Coin tracker

Updated 2026-12-07 01:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6331 (each once, at first sight)
- Scam filter: 4579 pass, 1752 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1137 | 1130 | -9% | -10% | 1109 | -34% | -36% | 968 | -39% | -48% | 35% of 1134 | +69% |
| jup_trend | 2370 | 2362 | -10% | -1% | 2315 | -15% | -3% | 2232 | -20% | -6% | 12% of 2362 | +39401% |
| soltracker | 2987 | 2955 | -15% | -49% | 2858 | -27% | -60% | 2621 | -39% | -64% | 15% of 2958 | +117% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6331 | 6284 | -12% | -13% | 6123 | -23% | -40% | 5679 | -31% | -51% | 17% of 6291 | +14956% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1752 | 1741 | -5% | -2% | 1704 | -30% | -24% | 1565 | -30% | -34% | 20% of 1742 | +53523% |
| pass | 4579 | 4543 | -15% | -20% | 4419 | -20% | -44% | 4114 | -31% | -53% | 16% of 4549 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3812 | 3777 | -16% | -47% | 3655 | -28% | -59% | 3312 | -40% | -64% | 17% of 3781 | +107% |
| yes | 2519 | 2507 | -7% | -0% | 2468 | -15% | -3% | 2367 | -18% | -6% | 17% of 2510 | +36959% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3947 | 3908 | -14% | -40% | 3794 | -28% | -56% | 3433 | -38% | -61% | 20% of 3915 | +104% |
| yes | 2370 | 2362 | -10% | -1% | 2315 | -15% | -3% | 2232 | -20% | -6% | 12% of 2362 | +39401% |
