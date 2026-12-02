# Coin tracker

Updated 2026-12-02 00:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2406 (each once, at first sight)
- Scam filter: 1667 pass, 739 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 280 | 274 | -20% | -25% | 238 | -42% | -51% | 134 | -50% | -68% | 29% of 276 | +58% |
| jup_trend | 1336 | 1321 | -7% | -0% | 1221 | -11% | -1% | 961 | -8% | -0% | 6% of 1321 | +74649% |
| soltracker | 857 | 833 | -20% | -46% | 754 | -34% | -59% | 485 | -38% | -61% | 12% of 833 | +72% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2406 | 2363 | -12% | -2% | 2154 | -21% | -9% | 1545 | -20% | -9% | 10% of 2365 | +42345% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 739 | 729 | -5% | -0% | 686 | -15% | -2% | 515 | -15% | -2% | 12% of 729 | +132882% |
| pass | 1667 | 1634 | -16% | -6% | 1468 | -24% | -15% | 1030 | -22% | -18% | 9% of 1636 | +37% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1068 | 1042 | -22% | -48% | 934 | -37% | -60% | 579 | -42% | -63% | 14% of 1043 | +71% |
| yes | 1338 | 1321 | -4% | -0% | 1220 | -9% | -1% | 966 | -7% | -0% | 7% of 1322 | +74709% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1070 | 1042 | -19% | -43% | 933 | -35% | -58% | 584 | -40% | -62% | 15% of 1044 | +69% |
| yes | 1336 | 1321 | -7% | -0% | 1221 | -11% | -1% | 961 | -8% | -0% | 6% of 1321 | +74649% |
