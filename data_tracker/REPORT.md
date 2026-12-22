# Coin tracker

Updated 2026-12-22 19:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 15628 (each once, at first sight)
- Scam filter: 10949 pass, 4679 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4300 | 4294 | -17% | -5% | 4269 | -28% | -21% | 4173 | -32% | -34% | 20% of 4294 | +21402% |
| soltracker | 10360 | 10341 | -18% | -51% | 10189 | -30% | -60% | 9813 | -33% | -64% | 15% of 10348 | +110% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 15628 | 15599 | -17% | -41% | 15424 | -29% | -56% | 14961 | -32% | -62% | 18% of 15610 | +5999% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4679 | 4673 | -12% | -35% | 4605 | -37% | -60% | 4452 | -39% | -65% | 23% of 4677 | +19880% |
| pass | 10949 | 10926 | -19% | -42% | 10819 | -25% | -55% | 10509 | -30% | -60% | 16% of 10933 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 11748 | 11728 | -19% | -51% | 11567 | -31% | -61% | 11171 | -34% | -65% | 17% of 11736 | +105% |
| yes | 3880 | 3871 | -10% | -1% | 3857 | -22% | -7% | 3790 | -26% | -15% | 23% of 3874 | +23677% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 11302 | 11279 | -17% | -48% | 11129 | -29% | -59% | 10762 | -33% | -63% | 17% of 11290 | +105% |
| yes | 4300 | 4294 | -17% | -5% | 4269 | -28% | -21% | 4173 | -32% | -34% | 20% of 4294 | +21402% |
