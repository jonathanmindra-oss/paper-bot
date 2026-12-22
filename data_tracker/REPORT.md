# Coin tracker

Updated 2026-12-22 19:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 15626 (each once, at first sight)
- Scam filter: 10947 pass, 4679 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4298 | 4294 | -17% | -5% | 4268 | -28% | -21% | 4172 | -32% | -34% | 20% of 4294 | +21407% |
| soltracker | 10360 | 10324 | -18% | -51% | 10189 | -30% | -60% | 9813 | -33% | -64% | 15% of 10331 | +110% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 15626 | 15582 | -17% | -41% | 15423 | -29% | -56% | 14960 | -32% | -62% | 18% of 15593 | +5999% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4679 | 4669 | -12% | -35% | 4604 | -37% | -60% | 4452 | -39% | -65% | 23% of 4673 | +19884% |
| pass | 10947 | 10913 | -19% | -42% | 10819 | -25% | -55% | 10508 | -30% | -60% | 16% of 10920 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 11748 | 11711 | -19% | -51% | 11567 | -31% | -61% | 11171 | -34% | -65% | 17% of 11719 | +105% |
| yes | 3878 | 3871 | -10% | -1% | 3856 | -22% | -7% | 3789 | -26% | -15% | 23% of 3874 | +23683% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 11302 | 11262 | -17% | -48% | 11129 | -29% | -59% | 10762 | -33% | -63% | 17% of 11273 | +105% |
| yes | 4298 | 4294 | -17% | -5% | 4268 | -28% | -21% | 4172 | -32% | -34% | 20% of 4294 | +21407% |
