# Coin tracker

Updated 2026-12-10 12:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 8268 (each once, at first sight)
- Scam filter: 6072 pass, 2196 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2830 | 2828 | -13% | -1% | 2809 | -20% | -6% | 2708 | -24% | -10% | 15% of 2828 | +32485% |
| soltracker | 4385 | 4362 | -17% | -49% | 4281 | -29% | -59% | 3916 | -31% | -64% | 15% of 4365 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 8268 | 8239 | -14% | -21% | 8139 | -25% | -49% | 7680 | -29% | -55% | 18% of 8246 | +11273% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2196 | 2188 | -6% | -4% | 2168 | -33% | -40% | 2056 | -33% | -53% | 22% of 2189 | +42097% |
| pass | 6072 | 6051 | -17% | -28% | 5971 | -23% | -50% | 5624 | -27% | -55% | 16% of 6057 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5405 | 5380 | -18% | -48% | 5292 | -30% | -59% | 4894 | -33% | -64% | 17% of 5384 | +101% |
| yes | 2863 | 2859 | -8% | -0% | 2847 | -18% | -3% | 2786 | -22% | -8% | 19% of 2862 | +32048% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 14 | +2% | -59% | 0% of 26 | +30% |
| no | 5412 | 5385 | -15% | -41% | 5304 | -28% | -56% | 4958 | -31% | -61% | 19% of 5392 | +98% |
| yes | 2830 | 2828 | -13% | -1% | 2809 | -20% | -6% | 2708 | -24% | -10% | 15% of 2828 | +32485% |
