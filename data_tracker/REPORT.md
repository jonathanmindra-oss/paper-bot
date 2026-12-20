# Coin tracker

Updated 2026-12-20 18:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 14379 (each once, at first sight)
- Scam filter: 10132 pass, 4247 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4067 | 4062 | -16% | -4% | 4044 | -28% | -17% | 3964 | -32% | -29% | 20% of 4062 | +22588% |
| soltracker | 9324 | 9291 | -19% | -51% | 9174 | -30% | -60% | 8818 | -34% | -64% | 16% of 9298 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 14379 | 14338 | -17% | -39% | 14204 | -29% | -56% | 13772 | -33% | -61% | 18% of 14349 | +6504% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4247 | 4231 | -12% | -31% | 4189 | -37% | -60% | 4034 | -38% | -65% | 23% of 4235 | +21841% |
| pass | 10132 | 10107 | -19% | -41% | 10015 | -26% | -55% | 9738 | -31% | -60% | 16% of 10114 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 10652 | 10616 | -20% | -51% | 10490 | -32% | -61% | 10113 | -35% | -65% | 17% of 10624 | +104% |
| yes | 3727 | 3722 | -10% | -1% | 3714 | -22% | -6% | 3659 | -26% | -14% | 22% of 3725 | +24585% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 10286 | 10250 | -17% | -48% | 10134 | -30% | -59% | 9782 | -34% | -63% | 18% of 10261 | +104% |
| yes | 4067 | 4062 | -16% | -4% | 4044 | -28% | -17% | 3964 | -32% | -29% | 20% of 4062 | +22588% |
