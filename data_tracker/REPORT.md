# Coin tracker

Updated 2026-12-05 20:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5550 (each once, at first sight)
- Scam filter: 4022 pass, 1528 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 938 | 928 | -7% | -7% | 877 | -31% | -28% | 809 | -41% | -51% | 34% of 932 | +65% |
| jup_trend | 2202 | 2197 | -10% | -1% | 2157 | -16% | -3% | 1994 | -19% | -6% | 11% of 2197 | +42280% |
| soltracker | 2549 | 2530 | -15% | -50% | 2440 | -24% | -59% | 2153 | -38% | -64% | 14% of 2533 | +120% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5550 | 5518 | -12% | -9% | 5341 | -21% | -35% | 4827 | -30% | -51% | 16% of 5525 | +17131% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1528 | 1521 | -6% | -2% | 1477 | -28% | -16% | 1352 | -30% | -32% | 17% of 1522 | +61725% |
| pass | 4022 | 3997 | -14% | -16% | 3864 | -18% | -41% | 3475 | -30% | -52% | 15% of 4003 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3218 | 3196 | -16% | -47% | 3068 | -27% | -59% | 2724 | -39% | -64% | 16% of 3200 | +108% |
| yes | 2332 | 2322 | -7% | -0% | 2273 | -13% | -3% | 2103 | -18% | -6% | 15% of 2325 | +40123% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3334 | 3307 | -13% | -40% | 3170 | -25% | -56% | 2819 | -37% | -62% | 19% of 3314 | +106% |
| yes | 2202 | 2197 | -10% | -1% | 2157 | -16% | -3% | 1994 | -19% | -6% | 11% of 2197 | +42280% |
