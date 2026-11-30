# Coin tracker

Updated 2026-11-30 23:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1470 (each once, at first sight)
- Scam filter: 973 pass, 497 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 131 | 126 | -28% | -29% | 93 | -45% | -51% | 0 | - | - | 27% of 128 | +48% |
| jup_trend | 920 | 905 | -3% | -0% | 781 | -3% | -1% | 0 | - | - | 2% of 905 | +116693% |
| soltracker | 454 | 432 | -19% | -43% | 326 | -33% | -59% | 0 | - | - | 11% of 432 | +75% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1470 | 1430 | -9% | -1% | 1185 | -14% | -3% | 0 | - | - | 7% of 1432 | +76933% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 497 | 488 | -1% | -0% | 411 | -10% | -1% | 0 | - | - | 10% of 488 | +221761% |
| pass | 973 | 942 | -13% | -2% | 774 | -17% | -5% | 0 | - | - | 6% of 944 | +27% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 544 | 517 | -23% | -45% | 385 | -35% | -60% | 0 | - | - | 12% of 518 | +73% |
| yes | 926 | 913 | -2% | -0% | 800 | -5% | -1% | 0 | - | - | 4% of 914 | +113922% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 550 | 525 | -20% | -40% | 404 | -36% | -59% | 0 | - | - | 15% of 527 | +70% |
| yes | 920 | 905 | -3% | -0% | 781 | -3% | -1% | 0 | - | - | 2% of 905 | +116693% |
