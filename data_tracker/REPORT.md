# Coin tracker

Updated 2026-12-05 23:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5620 (each once, at first sight)
- Scam filter: 4072 pass, 1548 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 950 | 942 | -8% | -7% | 896 | -32% | -29% | 815 | -41% | -51% | 34% of 946 | +65% |
| jup_trend | 2220 | 2211 | -10% | -1% | 2177 | -15% | -3% | 2028 | -20% | -6% | 11% of 2211 | +41892% |
| soltracker | 2591 | 2562 | -15% | -49% | 2474 | -24% | -59% | 2199 | -38% | -64% | 14% of 2565 | +120% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5620 | 5576 | -12% | -10% | 5413 | -21% | -35% | 4913 | -30% | -51% | 16% of 5583 | +16905% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1548 | 1536 | -6% | -2% | 1500 | -27% | -15% | 1372 | -29% | -31% | 17% of 1537 | +60781% |
| pass | 4072 | 4040 | -14% | -16% | 3913 | -18% | -41% | 3541 | -30% | -52% | 15% of 4046 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3268 | 3237 | -16% | -47% | 3113 | -27% | -59% | 2776 | -39% | -64% | 16% of 3241 | +109% |
| yes | 2352 | 2339 | -7% | -0% | 2300 | -13% | -3% | 2137 | -18% | -6% | 15% of 2342 | +39653% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3386 | 3351 | -13% | -40% | 3222 | -25% | -56% | 2871 | -37% | -62% | 19% of 3358 | +106% |
| yes | 2220 | 2211 | -10% | -1% | 2177 | -15% | -3% | 2028 | -20% | -6% | 11% of 2211 | +41892% |
