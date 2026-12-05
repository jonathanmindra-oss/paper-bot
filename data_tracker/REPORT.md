# Coin tracker

Updated 2026-12-05 21:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5566 (each once, at first sight)
- Scam filter: 4033 pass, 1533 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 940 | 932 | -7% | -7% | 885 | -31% | -29% | 809 | -41% | -51% | 34% of 936 | +65% |
| jup_trend | 2206 | 2200 | -10% | -1% | 2163 | -16% | -3% | 1998 | -20% | -6% | 11% of 2200 | +42162% |
| soltracker | 2559 | 2534 | -15% | -50% | 2455 | -24% | -59% | 2166 | -38% | -64% | 14% of 2537 | +121% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5566 | 5528 | -12% | -9% | 5370 | -21% | -35% | 4844 | -30% | -51% | 16% of 5535 | +17040% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1533 | 1522 | -6% | -2% | 1485 | -28% | -15% | 1354 | -30% | -33% | 17% of 1523 | +61394% |
| pass | 4033 | 4006 | -14% | -16% | 3885 | -18% | -41% | 3490 | -30% | -52% | 15% of 4012 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3229 | 3201 | -16% | -47% | 3088 | -27% | -59% | 2737 | -39% | -64% | 16% of 3205 | +109% |
| yes | 2337 | 2327 | -7% | -0% | 2282 | -13% | -3% | 2107 | -18% | -6% | 15% of 2330 | +39965% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3346 | 3314 | -13% | -40% | 3193 | -24% | -56% | 2832 | -37% | -62% | 19% of 3321 | +106% |
| yes | 2206 | 2200 | -10% | -1% | 2163 | -16% | -3% | 1998 | -20% | -6% | 11% of 2200 | +42162% |
