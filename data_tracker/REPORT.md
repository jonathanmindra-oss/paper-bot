# Coin tracker

Updated 2026-12-05 19:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5504 (each once, at first sight)
- Scam filter: 3984 pass, 1520 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 924 | 911 | -7% | -7% | 873 | -31% | -28% | 799 | -41% | -51% | 34% of 915 | +65% |
| jup_trend | 2192 | 2180 | -10% | -1% | 2150 | -15% | -3% | 1979 | -19% | -6% | 11% of 2180 | +42417% |
| soltracker | 2525 | 2498 | -14% | -50% | 2412 | -24% | -59% | 2134 | -38% | -64% | 14% of 2501 | +120% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5504 | 5453 | -12% | -9% | 5303 | -21% | -35% | 4783 | -30% | -50% | 16% of 5460 | +17254% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1520 | 1508 | -5% | -2% | 1463 | -27% | -15% | 1344 | -30% | -32% | 17% of 1509 | +62316% |
| pass | 3984 | 3945 | -14% | -16% | 3840 | -18% | -41% | 3439 | -30% | -52% | 15% of 3951 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3186 | 3148 | -15% | -47% | 3035 | -27% | -59% | 2696 | -39% | -64% | 16% of 3152 | +109% |
| yes | 2318 | 2305 | -7% | -0% | 2268 | -13% | -3% | 2087 | -17% | -6% | 15% of 2308 | +40212% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3298 | 3259 | -13% | -40% | 3139 | -25% | -56% | 2790 | -37% | -62% | 19% of 3266 | +106% |
| yes | 2192 | 2180 | -10% | -1% | 2150 | -15% | -3% | 1979 | -19% | -6% | 11% of 2180 | +42417% |
