# Coin tracker

Updated 2026-12-06 15:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6027 (each once, at first sight)
- Scam filter: 4352 pass, 1675 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1082 | 1066 | -9% | -9% | 1028 | -33% | -32% | 889 | -39% | -47% | 35% of 1070 | +66% |
| jup_trend | 2287 | 2282 | -10% | -1% | 2265 | -16% | -3% | 2165 | -20% | -6% | 11% of 2282 | +40267% |
| soltracker | 2810 | 2793 | -15% | -49% | 2737 | -26% | -60% | 2462 | -38% | -64% | 15% of 2796 | +117% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6027 | 5990 | -12% | -11% | 5881 | -23% | -39% | 5383 | -30% | -51% | 17% of 5997 | +15567% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1675 | 1664 | -5% | -2% | 1630 | -29% | -21% | 1488 | -30% | -32% | 19% of 1665 | +55946% |
| pass | 4352 | 4326 | -15% | -19% | 4251 | -20% | -43% | 3895 | -30% | -52% | 16% of 4332 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3583 | 3557 | -15% | -47% | 3466 | -28% | -59% | 3096 | -39% | -64% | 17% of 3561 | +106% |
| yes | 2444 | 2433 | -7% | -0% | 2415 | -14% | -3% | 2287 | -18% | -6% | 16% of 2436 | +37769% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3726 | 3694 | -13% | -40% | 3602 | -27% | -56% | 3204 | -37% | -61% | 20% of 3701 | +104% |
| yes | 2287 | 2282 | -10% | -1% | 2265 | -16% | -3% | 2165 | -20% | -6% | 11% of 2282 | +40267% |
