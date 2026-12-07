# Coin tracker

Updated 2026-12-07 01:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6315 (each once, at first sight)
- Scam filter: 4567 pass, 1748 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1136 | 1129 | -9% | -10% | 1108 | -34% | -36% | 967 | -39% | -48% | 35% of 1133 | +69% |
| jup_trend | 2370 | 2360 | -10% | -1% | 2313 | -15% | -3% | 2231 | -20% | -6% | 12% of 2360 | +39435% |
| soltracker | 2972 | 2946 | -15% | -49% | 2858 | -27% | -60% | 2621 | -39% | -64% | 15% of 2949 | +117% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6315 | 6272 | -12% | -13% | 6120 | -23% | -40% | 5677 | -31% | -51% | 17% of 6279 | +14963% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1748 | 1739 | -5% | -2% | 1704 | -30% | -24% | 1564 | -30% | -35% | 20% of 1740 | +53523% |
| pass | 4567 | 4533 | -15% | -20% | 4416 | -20% | -44% | 4113 | -31% | -53% | 16% of 4539 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3797 | 3767 | -16% | -47% | 3654 | -28% | -59% | 3312 | -40% | -64% | 17% of 3771 | +107% |
| yes | 2518 | 2505 | -7% | -0% | 2466 | -15% | -3% | 2365 | -18% | -6% | 17% of 2508 | +36989% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3931 | 3898 | -14% | -40% | 3793 | -28% | -56% | 3432 | -38% | -61% | 20% of 3905 | +104% |
| yes | 2370 | 2360 | -10% | -1% | 2313 | -15% | -3% | 2231 | -20% | -6% | 12% of 2360 | +39435% |
