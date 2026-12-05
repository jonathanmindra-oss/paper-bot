# Coin tracker

Updated 2026-12-05 20:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5526 (each once, at first sight)
- Scam filter: 4004 pass, 1522 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 932 | 917 | -7% | -7% | 876 | -31% | -28% | 804 | -40% | -51% | 34% of 921 | +65% |
| jup_trend | 2198 | 2188 | -10% | -1% | 2155 | -16% | -3% | 1986 | -19% | -6% | 11% of 2188 | +42319% |
| soltracker | 2533 | 2510 | -14% | -50% | 2420 | -24% | -59% | 2143 | -38% | -64% | 14% of 2513 | +120% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5526 | 5478 | -12% | -9% | 5319 | -21% | -35% | 4804 | -30% | -50% | 16% of 5485 | +17202% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1522 | 1515 | -5% | -2% | 1468 | -27% | -15% | 1347 | -30% | -32% | 17% of 1516 | +62103% |
| pass | 4004 | 3963 | -14% | -16% | 3851 | -19% | -41% | 3457 | -30% | -52% | 15% of 3969 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3200 | 3165 | -16% | -47% | 3047 | -27% | -59% | 2711 | -39% | -64% | 16% of 3169 | +108% |
| yes | 2326 | 2313 | -7% | -0% | 2272 | -13% | -3% | 2093 | -18% | -6% | 15% of 2316 | +40141% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3314 | 3276 | -13% | -40% | 3150 | -25% | -56% | 2804 | -37% | -62% | 19% of 3283 | +106% |
| yes | 2198 | 2188 | -10% | -1% | 2155 | -16% | -3% | 1986 | -19% | -6% | 11% of 2188 | +42319% |
