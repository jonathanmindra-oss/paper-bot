# Coin tracker

Updated 2026-11-30 20:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1364 (each once, at first sight)
- Scam filter: 892 pass, 472 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 115 | 105 | -28% | -21% | 81 | -44% | -50% | 0 | - | - | 30% of 107 | +51% |
| jup_trend | 881 | 847 | -2% | -0% | 720 | -3% | -1% | 0 | - | - | 2% of 847 | +126576% |
| soltracker | 391 | 367 | -17% | -47% | 258 | -29% | -58% | 0 | - | - | 11% of 367 | +84% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1364 | 1299 | -8% | -1% | 1047 | -12% | -3% | 0 | - | - | 7% of 1301 | +87068% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 472 | 448 | -0% | -0% | 376 | -10% | -1% | 0 | - | - | 9% of 448 | +242401% |
| pass | 892 | 851 | -12% | -2% | 671 | -13% | -4% | 0 | - | - | 5% of 853 | +25% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 468 | 435 | -21% | -47% | 309 | -32% | -58% | 0 | - | - | 12% of 436 | +76% |
| yes | 896 | 864 | -2% | -0% | 738 | -4% | -1% | 0 | - | - | 4% of 865 | +123491% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 483 | 452 | -19% | -44% | 327 | -32% | -57% | 0 | - | - | 15% of 454 | +77% |
| yes | 881 | 847 | -2% | -0% | 720 | -3% | -1% | 0 | - | - | 2% of 847 | +126576% |
