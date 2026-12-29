# Coin tracker

Updated 2026-12-29 18:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 19912 (each once, at first sight)
- Scam filter: 13606 pass, 6306 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5163 | 5154 | -18% | -10% | 5128 | -31% | -37% | 5034 | -35% | -53% | 22% of 5154 | +18570% |
| soltracker | 13835 | 13801 | -19% | -51% | 13682 | -33% | -60% | 13341 | -36% | -64% | 16% of 13808 | +103% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 19912 | 19866 | -18% | -43% | 19723 | -32% | -58% | 19293 | -35% | -63% | 18% of 19877 | +4901% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6306 | 6289 | -14% | -40% | 6228 | -40% | -61% | 6079 | -43% | -65% | 23% of 6293 | +14725% |
| pass | 13606 | 13577 | -20% | -44% | 13495 | -28% | -56% | 13214 | -32% | -61% | 16% of 13584 | +367% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15442 | 15407 | -20% | -51% | 15283 | -34% | -61% | 14921 | -38% | -65% | 17% of 15415 | +100% |
| yes | 4470 | 4459 | -11% | -2% | 4440 | -24% | -11% | 4372 | -27% | -20% | 24% of 4462 | +21432% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14723 | 14686 | -18% | -49% | 14569 | -32% | -59% | 14233 | -36% | -63% | 17% of 14697 | +100% |
| yes | 5163 | 5154 | -18% | -10% | 5128 | -31% | -37% | 5034 | -35% | -53% | 22% of 5154 | +18570% |
