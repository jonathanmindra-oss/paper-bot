# Coin tracker

Updated 2026-12-16 19:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 12048 (each once, at first sight)
- Scam filter: 8609 pass, 3439 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3633 | 3628 | -15% | -3% | 3601 | -25% | -12% | 3503 | -29% | -20% | 18% of 3628 | +25357% |
| soltracker | 7404 | 7362 | -18% | -51% | 7243 | -29% | -61% | 6904 | -36% | -65% | 16% of 7368 | +110% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 12048 | 11998 | -16% | -35% | 11852 | -28% | -55% | 11422 | -34% | -60% | 18% of 12008 | +7775% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3439 | 3415 | -11% | -22% | 3364 | -38% | -59% | 3217 | -40% | -64% | 23% of 3418 | +27174% |
| pass | 8609 | 8583 | -19% | -38% | 8488 | -23% | -54% | 8205 | -31% | -59% | 16% of 8590 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 8615 | 8572 | -19% | -51% | 8446 | -31% | -61% | 8083 | -37% | -65% | 17% of 8579 | +104% |
| yes | 3433 | 3426 | -9% | -1% | 3406 | -20% | -5% | 3339 | -25% | -11% | 21% of 3429 | +26801% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8389 | 8344 | -17% | -47% | 8225 | -29% | -59% | 7893 | -35% | -63% | 19% of 8354 | +103% |
| yes | 3633 | 3628 | -15% | -3% | 3601 | -25% | -12% | 3503 | -29% | -20% | 18% of 3628 | +25357% |
