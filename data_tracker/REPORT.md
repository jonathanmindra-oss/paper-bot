# Coin tracker

Updated 2026-12-21 03:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 14617 (each once, at first sight)
- Scam filter: 10283 pass, 4334 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4110 | 4104 | -16% | -4% | 4080 | -28% | -18% | 4020 | -32% | -30% | 20% of 4104 | +22390% |
| soltracker | 9521 | 9493 | -18% | -51% | 9382 | -30% | -60% | 9028 | -34% | -64% | 16% of 9500 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 14617 | 14580 | -17% | -39% | 14445 | -29% | -56% | 14034 | -33% | -61% | 18% of 14591 | +6397% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4334 | 4325 | -11% | -31% | 4270 | -37% | -60% | 4124 | -38% | -65% | 23% of 4329 | +21429% |
| pass | 10283 | 10255 | -19% | -41% | 10175 | -26% | -55% | 9910 | -31% | -60% | 16% of 10262 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 10859 | 10829 | -19% | -51% | 10713 | -31% | -61% | 10341 | -36% | -65% | 17% of 10837 | +104% |
| yes | 3758 | 3751 | -10% | -1% | 3732 | -22% | -6% | 3693 | -27% | -14% | 23% of 3754 | +24467% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 10481 | 10450 | -17% | -48% | 10339 | -29% | -59% | 9988 | -34% | -63% | 18% of 10461 | +104% |
| yes | 4110 | 4104 | -16% | -4% | 4080 | -28% | -18% | 4020 | -32% | -30% | 20% of 4104 | +22390% |
