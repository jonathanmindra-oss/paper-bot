# Coin tracker

Updated 2026-12-05 21:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5550 (each once, at first sight)
- Scam filter: 4022 pass, 1528 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 938 | 928 | -7% | -7% | 880 | -31% | -29% | 809 | -41% | -51% | 34% of 932 | +65% |
| jup_trend | 2202 | 2198 | -10% | -1% | 2158 | -16% | -3% | 1995 | -19% | -6% | 11% of 2198 | +42260% |
| soltracker | 2549 | 2530 | -15% | -50% | 2440 | -24% | -59% | 2153 | -38% | -64% | 14% of 2533 | +120% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5550 | 5519 | -12% | -9% | 5345 | -21% | -35% | 4828 | -30% | -51% | 16% of 5526 | +17119% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1528 | 1521 | -6% | -2% | 1479 | -28% | -16% | 1352 | -30% | -32% | 17% of 1522 | +61642% |
| pass | 4022 | 3998 | -14% | -16% | 3866 | -18% | -41% | 3476 | -30% | -52% | 15% of 4004 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3218 | 3196 | -16% | -47% | 3070 | -27% | -59% | 2724 | -39% | -64% | 16% of 3200 | +108% |
| yes | 2332 | 2323 | -7% | -0% | 2275 | -13% | -3% | 2104 | -18% | -6% | 15% of 2326 | +40088% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3334 | 3307 | -13% | -40% | 3173 | -25% | -56% | 2819 | -37% | -62% | 19% of 3314 | +106% |
| yes | 2202 | 2198 | -10% | -1% | 2158 | -16% | -3% | 1995 | -19% | -6% | 11% of 2198 | +42260% |
