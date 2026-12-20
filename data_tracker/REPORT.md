# Coin tracker

Updated 2026-12-20 20:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 14442 (each once, at first sight)
- Scam filter: 10174 pass, 4268 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4078 | 4074 | -16% | -4% | 4049 | -28% | -17% | 3981 | -32% | -29% | 20% of 4074 | +22560% |
| soltracker | 9377 | 9342 | -18% | -51% | 9224 | -30% | -60% | 8880 | -34% | -64% | 16% of 9349 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 14442 | 14400 | -17% | -39% | 14259 | -29% | -56% | 13850 | -33% | -61% | 18% of 14411 | +6479% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4268 | 4252 | -12% | -31% | 4208 | -37% | -60% | 4063 | -38% | -65% | 23% of 4256 | +21743% |
| pass | 10174 | 10148 | -19% | -41% | 10051 | -26% | -55% | 9787 | -31% | -60% | 16% of 10155 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 10709 | 10672 | -20% | -51% | 10542 | -32% | -61% | 10180 | -35% | -65% | 17% of 10680 | +103% |
| yes | 3733 | 3728 | -10% | -1% | 3717 | -22% | -6% | 3670 | -26% | -14% | 22% of 3731 | +24565% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 10338 | 10300 | -17% | -48% | 10184 | -30% | -59% | 9843 | -34% | -63% | 18% of 10311 | +104% |
| yes | 4078 | 4074 | -16% | -4% | 4049 | -28% | -17% | 3981 | -32% | -29% | 20% of 4074 | +22560% |
