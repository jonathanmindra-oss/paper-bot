# Coin tracker

Updated 2026-12-06 16:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6046 (each once, at first sight)
- Scam filter: 4364 pass, 1682 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1092 | 1076 | -9% | -9% | 1030 | -33% | -32% | 893 | -39% | -47% | 35% of 1080 | +66% |
| jup_trend | 2291 | 2285 | -10% | -1% | 2265 | -16% | -3% | 2172 | -20% | -6% | 11% of 2285 | +40267% |
| soltracker | 2817 | 2800 | -15% | -49% | 2744 | -26% | -60% | 2469 | -38% | -64% | 15% of 2803 | +117% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6046 | 6009 | -12% | -11% | 5890 | -23% | -39% | 5401 | -30% | -51% | 17% of 6016 | +15543% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1682 | 1671 | -5% | -2% | 1632 | -29% | -21% | 1496 | -30% | -31% | 19% of 1672 | +55878% |
| pass | 4364 | 4338 | -15% | -19% | 4258 | -20% | -43% | 3905 | -30% | -52% | 16% of 4344 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3596 | 3569 | -16% | -47% | 3475 | -28% | -59% | 3106 | -39% | -64% | 17% of 3573 | +106% |
| yes | 2450 | 2440 | -7% | -0% | 2415 | -14% | -3% | 2295 | -18% | -6% | 16% of 2443 | +37769% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3741 | 3710 | -13% | -40% | 3611 | -27% | -56% | 3215 | -37% | -61% | 20% of 3717 | +103% |
| yes | 2291 | 2285 | -10% | -1% | 2265 | -16% | -3% | 2172 | -20% | -6% | 11% of 2285 | +40267% |
