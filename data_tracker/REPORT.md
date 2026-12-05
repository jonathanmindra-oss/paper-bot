# Coin tracker

Updated 2026-12-05 20:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5528 (each once, at first sight)
- Scam filter: 4006 pass, 1522 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 934 | 918 | -7% | -7% | 876 | -31% | -28% | 804 | -40% | -51% | 34% of 922 | +65% |
| jup_trend | 2198 | 2189 | -10% | -1% | 2155 | -16% | -3% | 1986 | -19% | -6% | 11% of 2189 | +42319% |
| soltracker | 2533 | 2510 | -14% | -50% | 2431 | -24% | -59% | 2143 | -38% | -64% | 14% of 2513 | +120% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5528 | 5480 | -12% | -9% | 5330 | -21% | -35% | 4804 | -30% | -50% | 16% of 5487 | +17167% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1522 | 1515 | -5% | -2% | 1475 | -28% | -15% | 1347 | -30% | -32% | 17% of 1516 | +61809% |
| pass | 4006 | 3965 | -14% | -15% | 3855 | -18% | -41% | 3457 | -30% | -52% | 15% of 3971 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3201 | 3167 | -16% | -47% | 3058 | -27% | -59% | 2711 | -39% | -64% | 16% of 3171 | +108% |
| yes | 2327 | 2313 | -7% | -0% | 2272 | -13% | -3% | 2093 | -18% | -6% | 15% of 2316 | +40141% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3316 | 3277 | -13% | -40% | 3161 | -24% | -56% | 2804 | -37% | -62% | 19% of 3284 | +106% |
| yes | 2198 | 2189 | -10% | -1% | 2155 | -16% | -3% | 1986 | -19% | -6% | 11% of 2189 | +42319% |
