# Coin tracker

Updated 2026-12-05 21:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5569 (each once, at first sight)
- Scam filter: 4036 pass, 1533 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 940 | 933 | -7% | -7% | 888 | -31% | -29% | 809 | -41% | -51% | 34% of 937 | +65% |
| jup_trend | 2209 | 2201 | -10% | -1% | 2164 | -16% | -3% | 2001 | -20% | -6% | 11% of 2201 | +42143% |
| soltracker | 2559 | 2534 | -15% | -50% | 2455 | -24% | -59% | 2173 | -38% | -64% | 14% of 2537 | +121% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5569 | 5530 | -12% | -9% | 5374 | -21% | -35% | 4854 | -30% | -51% | 16% of 5537 | +17027% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1533 | 1522 | -6% | -2% | 1487 | -28% | -15% | 1357 | -30% | -33% | 17% of 1523 | +61311% |
| pass | 4036 | 4008 | -14% | -16% | 3887 | -18% | -41% | 3497 | -30% | -52% | 15% of 4014 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3232 | 3202 | -16% | -47% | 3089 | -27% | -59% | 2745 | -39% | -64% | 16% of 3206 | +109% |
| yes | 2337 | 2328 | -7% | -0% | 2285 | -13% | -3% | 2109 | -18% | -6% | 15% of 2331 | +39913% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3346 | 3315 | -13% | -40% | 3196 | -24% | -56% | 2839 | -37% | -62% | 19% of 3322 | +106% |
| yes | 2209 | 2201 | -10% | -1% | 2164 | -16% | -3% | 2001 | -20% | -6% | 11% of 2201 | +42143% |
