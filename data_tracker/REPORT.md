# Coin tracker

Updated 2026-11-30 20:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1369 (each once, at first sight)
- Scam filter: 896 pass, 473 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 115 | 107 | -28% | -21% | 81 | -44% | -50% | 0 | - | - | 29% of 109 | +51% |
| jup_trend | 886 | 854 | -2% | -0% | 727 | -3% | -1% | 0 | - | - | 2% of 854 | +125357% |
| soltracker | 391 | 382 | -17% | -45% | 258 | -29% | -58% | 0 | - | - | 10% of 382 | +84% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1369 | 1321 | -8% | -1% | 1054 | -12% | -3% | 0 | - | - | 6% of 1323 | +86489% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 473 | 456 | -0% | -0% | 379 | -10% | -1% | 0 | - | - | 9% of 456 | +240482% |
| pass | 896 | 865 | -13% | -2% | 675 | -13% | -4% | 0 | - | - | 5% of 867 | +25% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 468 | 451 | -21% | -46% | 309 | -32% | -58% | 0 | - | - | 12% of 452 | +76% |
| yes | 901 | 870 | -2% | -0% | 745 | -4% | -1% | 0 | - | - | 4% of 871 | +122330% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 483 | 467 | -19% | -42% | 327 | -32% | -57% | 0 | - | - | 15% of 469 | +77% |
| yes | 886 | 854 | -2% | -0% | 727 | -3% | -1% | 0 | - | - | 2% of 854 | +125357% |
