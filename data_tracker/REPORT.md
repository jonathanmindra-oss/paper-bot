# Coin tracker

Updated 2026-12-07 01:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6314 (each once, at first sight)
- Scam filter: 4566 pass, 1748 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1136 | 1128 | -9% | -10% | 1108 | -34% | -36% | 965 | -39% | -48% | 35% of 1132 | +69% |
| jup_trend | 2369 | 2356 | -10% | -1% | 2313 | -15% | -3% | 2231 | -20% | -6% | 12% of 2356 | +39435% |
| soltracker | 2972 | 2946 | -15% | -49% | 2858 | -27% | -60% | 2615 | -39% | -64% | 15% of 2949 | +117% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6314 | 6267 | -12% | -13% | 6120 | -23% | -40% | 5669 | -31% | -51% | 17% of 6274 | +14963% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1748 | 1737 | -5% | -2% | 1704 | -30% | -24% | 1561 | -31% | -35% | 20% of 1738 | +53523% |
| pass | 4566 | 4530 | -15% | -20% | 4416 | -20% | -44% | 4108 | -31% | -53% | 16% of 4536 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3797 | 3766 | -16% | -47% | 3654 | -28% | -59% | 3305 | -40% | -64% | 17% of 3770 | +107% |
| yes | 2517 | 2501 | -7% | -0% | 2466 | -15% | -3% | 2364 | -18% | -6% | 17% of 2504 | +36989% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3931 | 3897 | -14% | -40% | 3793 | -28% | -56% | 3424 | -38% | -61% | 20% of 3904 | +104% |
| yes | 2369 | 2356 | -10% | -1% | 2313 | -15% | -3% | 2231 | -20% | -6% | 12% of 2356 | +39435% |
