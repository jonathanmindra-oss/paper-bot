# Coin tracker

Updated 2026-12-06 18:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6105 (each once, at first sight)
- Scam filter: 4408 pass, 1697 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1107 | 1093 | -9% | -10% | 1052 | -33% | -34% | 913 | -39% | -47% | 35% of 1097 | +67% |
| jup_trend | 2305 | 2296 | -10% | -1% | 2268 | -14% | -3% | 2182 | -20% | -6% | 11% of 2296 | +40216% |
| soltracker | 2850 | 2830 | -15% | -49% | 2754 | -26% | -60% | 2499 | -38% | -64% | 15% of 2833 | +117% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6105 | 6062 | -12% | -11% | 5924 | -22% | -39% | 5458 | -30% | -51% | 17% of 6069 | +15455% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1697 | 1686 | -5% | -2% | 1642 | -29% | -22% | 1510 | -30% | -33% | 19% of 1687 | +55538% |
| pass | 4408 | 4376 | -15% | -19% | 4282 | -19% | -43% | 3948 | -30% | -52% | 16% of 4382 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3641 | 3611 | -16% | -47% | 3504 | -27% | -59% | 3151 | -39% | -64% | 17% of 3615 | +107% |
| yes | 2464 | 2451 | -7% | -0% | 2420 | -14% | -3% | 2307 | -18% | -6% | 16% of 2454 | +37691% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3786 | 3752 | -14% | -40% | 3642 | -27% | -56% | 3262 | -37% | -61% | 20% of 3759 | +103% |
| yes | 2305 | 2296 | -10% | -1% | 2268 | -14% | -3% | 2182 | -20% | -6% | 11% of 2296 | +40216% |
