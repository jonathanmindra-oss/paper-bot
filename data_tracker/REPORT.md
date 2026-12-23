# Coin tracker

Updated 2026-12-23 21:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 16380 (each once, at first sight)
- Scam filter: 11406 pass, 4974 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4460 | 4452 | -17% | -5% | 4424 | -28% | -24% | 4324 | -32% | -38% | 21% of 4452 | +20657% |
| soltracker | 10958 | 10916 | -18% | -51% | 10772 | -31% | -60% | 10405 | -33% | -64% | 16% of 10923 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 16380 | 16326 | -17% | -41% | 16155 | -29% | -57% | 15692 | -33% | -62% | 18% of 16337 | +5731% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4974 | 4950 | -12% | -36% | 4869 | -38% | -60% | 4706 | -39% | -65% | 23% of 4954 | +18808% |
| pass | 11406 | 11376 | -18% | -43% | 11286 | -26% | -55% | 10986 | -30% | -61% | 16% of 11383 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 12385 | 12339 | -19% | -51% | 12190 | -32% | -61% | 11795 | -35% | -65% | 17% of 12347 | +105% |
| yes | 3995 | 3987 | -10% | -1% | 3965 | -22% | -8% | 3897 | -26% | -16% | 23% of 3990 | +23035% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 11894 | 11848 | -17% | -48% | 11705 | -30% | -59% | 11342 | -33% | -63% | 17% of 11859 | +104% |
| yes | 4460 | 4452 | -17% | -5% | 4424 | -28% | -24% | 4324 | -32% | -38% | 21% of 4452 | +20657% |
