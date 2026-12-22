# Coin tracker

Updated 2026-12-22 08:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 15343 (each once, at first sight)
- Scam filter: 10762 pass, 4581 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4255 | 4253 | -17% | -5% | 4228 | -28% | -20% | 4132 | -31% | -33% | 20% of 4253 | +21609% |
| soltracker | 10117 | 10089 | -18% | -51% | 10008 | -31% | -60% | 9599 | -33% | -64% | 16% of 10096 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 15343 | 15310 | -17% | -40% | 15205 | -29% | -56% | 14710 | -32% | -62% | 18% of 15321 | +6083% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4581 | 4571 | -12% | -32% | 4535 | -37% | -60% | 4370 | -39% | -65% | 23% of 4575 | +20184% |
| pass | 10762 | 10739 | -19% | -42% | 10670 | -26% | -55% | 10340 | -30% | -60% | 16% of 10746 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 11493 | 11463 | -19% | -51% | 11376 | -32% | -61% | 10942 | -35% | -65% | 17% of 11471 | +104% |
| yes | 3850 | 3847 | -10% | -1% | 3829 | -22% | -7% | 3768 | -26% | -14% | 23% of 3850 | +23849% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 11062 | 11031 | -17% | -48% | 10951 | -30% | -59% | 10552 | -33% | -63% | 18% of 11042 | +104% |
| yes | 4255 | 4253 | -17% | -5% | 4228 | -28% | -20% | 4132 | -31% | -33% | 20% of 4253 | +21609% |
