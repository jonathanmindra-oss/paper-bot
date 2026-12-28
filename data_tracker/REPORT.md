# Coin tracker

Updated 2026-12-28 20:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 19377 (each once, at first sight)
- Scam filter: 13268 pass, 6109 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5056 | 5045 | -18% | -9% | 5001 | -31% | -34% | 4931 | -35% | -51% | 22% of 5045 | +18283% |
| soltracker | 13401 | 13379 | -19% | -51% | 13218 | -33% | -60% | 12883 | -36% | -64% | 16% of 13386 | +103% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 19377 | 19341 | -18% | -43% | 19141 | -32% | -58% | 18741 | -35% | -63% | 18% of 19352 | +4850% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6109 | 6095 | -14% | -40% | 6008 | -40% | -61% | 5863 | -42% | -65% | 23% of 6099 | +15260% |
| pass | 13268 | 13246 | -20% | -44% | 13133 | -28% | -56% | 12878 | -32% | -61% | 16% of 13253 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 14988 | 14961 | -20% | -51% | 14787 | -34% | -61% | 14440 | -37% | -65% | 17% of 14969 | +100% |
| yes | 4389 | 4380 | -11% | -2% | 4354 | -24% | -10% | 4301 | -28% | -19% | 24% of 4383 | +20985% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14295 | 14270 | -18% | -49% | 14114 | -32% | -59% | 13784 | -35% | -63% | 17% of 14281 | +100% |
| yes | 5056 | 5045 | -18% | -9% | 5001 | -31% | -34% | 4931 | -35% | -51% | 22% of 5045 | +18283% |
