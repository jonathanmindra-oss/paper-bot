# Coin tracker

Updated 2026-11-30 21:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1391 (each once, at first sight)
- Scam filter: 916 pass, 475 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 118 | 113 | -29% | -24% | 85 | -44% | -49% | 0 | - | - | 29% of 115 | +50% |
| jup_trend | 893 | 872 | -2% | -0% | 734 | -3% | -1% | 0 | - | - | 2% of 872 | +124163% |
| soltracker | 404 | 382 | -17% | -45% | 273 | -30% | -58% | 0 | - | - | 10% of 382 | +82% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1391 | 1345 | -8% | -1% | 1079 | -12% | -3% | 0 | - | - | 7% of 1347 | +84487% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 475 | 464 | -1% | -0% | 386 | -11% | -1% | 0 | - | - | 9% of 464 | +236123% |
| pass | 916 | 881 | -13% | -2% | 693 | -13% | -4% | 0 | - | - | 5% of 883 | +27% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 485 | 457 | -21% | -46% | 327 | -32% | -58% | 0 | - | - | 12% of 458 | +78% |
| yes | 906 | 888 | -2% | -0% | 752 | -4% | -1% | 0 | - | - | 4% of 889 | +121192% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 498 | 473 | -19% | -43% | 345 | -33% | -57% | 0 | - | - | 15% of 475 | +75% |
| yes | 893 | 872 | -2% | -0% | 734 | -3% | -1% | 0 | - | - | 2% of 872 | +124163% |
