# Coin tracker

Updated 2026-12-06 16:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6054 (each once, at first sight)
- Scam filter: 4370 pass, 1684 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1094 | 1078 | -9% | -9% | 1032 | -33% | -32% | 894 | -39% | -47% | 35% of 1082 | +66% |
| jup_trend | 2292 | 2286 | -10% | -1% | 2265 | -16% | -3% | 2176 | -20% | -6% | 11% of 2286 | +40267% |
| soltracker | 2824 | 2807 | -15% | -49% | 2748 | -26% | -60% | 2469 | -38% | -64% | 15% of 2810 | +117% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6054 | 6019 | -12% | -11% | 5896 | -23% | -39% | 5405 | -30% | -51% | 17% of 6026 | +15527% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1684 | 1674 | -5% | -2% | 1633 | -29% | -21% | 1499 | -30% | -31% | 19% of 1675 | +55844% |
| pass | 4370 | 4345 | -15% | -19% | 4263 | -20% | -43% | 3906 | -30% | -52% | 16% of 4351 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3603 | 3579 | -16% | -47% | 3480 | -28% | -59% | 3106 | -39% | -64% | 17% of 3583 | +106% |
| yes | 2451 | 2440 | -7% | -0% | 2416 | -14% | -3% | 2299 | -17% | -6% | 16% of 2443 | +37753% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3748 | 3719 | -13% | -40% | 3617 | -27% | -56% | 3215 | -37% | -61% | 20% of 3726 | +103% |
| yes | 2292 | 2286 | -10% | -1% | 2265 | -16% | -3% | 2176 | -20% | -6% | 11% of 2286 | +40267% |
