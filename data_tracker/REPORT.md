# Coin tracker

Updated 2026-12-05 22:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5577 (each once, at first sight)
- Scam filter: 4042 pass, 1535 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 941 | 934 | -7% | -7% | 889 | -32% | -29% | 810 | -41% | -51% | 34% of 938 | +65% |
| jup_trend | 2210 | 2202 | -10% | -1% | 2165 | -16% | -3% | 2003 | -20% | -6% | 11% of 2202 | +42123% |
| soltracker | 2565 | 2546 | -15% | -49% | 2462 | -24% | -59% | 2173 | -38% | -64% | 14% of 2549 | +121% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5577 | 5543 | -12% | -9% | 5383 | -21% | -35% | 4857 | -30% | -51% | 16% of 5550 | +16999% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1535 | 1527 | -5% | -2% | 1488 | -28% | -15% | 1359 | -30% | -33% | 17% of 1528 | +61270% |
| pass | 4042 | 4016 | -14% | -16% | 3895 | -18% | -41% | 3498 | -30% | -52% | 15% of 4022 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3239 | 3214 | -16% | -47% | 3096 | -27% | -59% | 2747 | -39% | -64% | 16% of 3218 | +109% |
| yes | 2338 | 2329 | -7% | -0% | 2287 | -13% | -3% | 2110 | -18% | -6% | 15% of 2332 | +39878% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3353 | 3327 | -13% | -40% | 3204 | -24% | -56% | 2840 | -37% | -62% | 19% of 3334 | +106% |
| yes | 2210 | 2202 | -10% | -1% | 2165 | -16% | -3% | 2003 | -20% | -6% | 11% of 2202 | +42123% |
