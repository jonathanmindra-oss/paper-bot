# Coin tracker

Updated 2026-12-06 18:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6089 (each once, at first sight)
- Scam filter: 4398 pass, 1691 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1103 | 1090 | -9% | -9% | 1046 | -33% | -33% | 907 | -39% | -47% | 35% of 1094 | +67% |
| jup_trend | 2302 | 2292 | -10% | -1% | 2268 | -14% | -3% | 2180 | -20% | -6% | 11% of 2292 | +40216% |
| soltracker | 2841 | 2821 | -15% | -49% | 2754 | -26% | -60% | 2499 | -38% | -64% | 15% of 2824 | +117% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6089 | 6047 | -12% | -11% | 5918 | -22% | -39% | 5450 | -30% | -51% | 17% of 6054 | +15471% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1691 | 1683 | -5% | -2% | 1640 | -29% | -22% | 1508 | -30% | -32% | 19% of 1684 | +55606% |
| pass | 4398 | 4364 | -15% | -19% | 4278 | -19% | -43% | 3942 | -30% | -52% | 16% of 4370 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3629 | 3599 | -16% | -47% | 3499 | -27% | -59% | 3146 | -39% | -64% | 17% of 3603 | +107% |
| yes | 2460 | 2448 | -7% | -0% | 2419 | -14% | -3% | 2304 | -18% | -6% | 16% of 2451 | +37707% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3773 | 3741 | -14% | -40% | 3636 | -27% | -56% | 3256 | -37% | -61% | 20% of 3748 | +103% |
| yes | 2302 | 2292 | -10% | -1% | 2268 | -14% | -3% | 2180 | -20% | -6% | 11% of 2292 | +40216% |
