# Coin tracker

Updated 2026-11-30 21:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1389 (each once, at first sight)
- Scam filter: 915 pass, 474 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 118 | 113 | -29% | -24% | 83 | -44% | -50% | 0 | - | - | 29% of 115 | +51% |
| jup_trend | 891 | 870 | -2% | -0% | 730 | -3% | -1% | 0 | - | - | 2% of 870 | +124842% |
| soltracker | 404 | 382 | -17% | -45% | 273 | -30% | -58% | 0 | - | - | 10% of 382 | +82% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1389 | 1343 | -8% | -1% | 1074 | -13% | -3% | 0 | - | - | 7% of 1345 | +84879% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 474 | 463 | -1% | -0% | 385 | -11% | -1% | 0 | - | - | 9% of 463 | +236736% |
| pass | 915 | 880 | -12% | -2% | 689 | -14% | -4% | 0 | - | - | 5% of 882 | +25% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 485 | 456 | -21% | -46% | 326 | -33% | -58% | 0 | - | - | 12% of 457 | +74% |
| yes | 904 | 887 | -2% | -0% | 748 | -4% | -1% | 0 | - | - | 4% of 888 | +121840% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 498 | 473 | -19% | -43% | 344 | -33% | -57% | 0 | - | - | 15% of 475 | +75% |
| yes | 891 | 870 | -2% | -0% | 730 | -3% | -1% | 0 | - | - | 2% of 870 | +124842% |
