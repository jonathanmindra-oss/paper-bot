# Coin tracker

Updated 2026-11-30 16:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1184 (each once, at first sight)
- Scam filter: 775 pass, 409 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 95 | 91 | -26% | -20% | 54 | -39% | -30% | 0 | - | - | 29% of 93 | +51% |
| jup_trend | 778 | 758 | -1% | -0% | 571 | -3% | -1% | 0 | - | - | 1% of 758 | +159601% |
| soltracker | 326 | 292 | -11% | -43% | 185 | -21% | -55% | 0 | - | - | 11% of 292 | +83% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1184 | 1128 | -5% | -1% | 801 | -10% | -2% | 0 | - | - | 6% of 1130 | +113795% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 409 | 397 | +2% | -0% | 287 | -6% | -1% | 0 | - | - | 9% of 397 | +317552% |
| pass | 775 | 731 | -9% | -1% | 514 | -12% | -3% | 0 | - | - | 4% of 733 | +24% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 386 | 349 | -16% | -44% | 217 | -25% | -56% | 0 | - | - | 12% of 350 | +78% |
| yes | 798 | 779 | -0% | -0% | 584 | -4% | -1% | 0 | - | - | 3% of 780 | +156050% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 406 | 370 | -14% | -39% | 230 | -25% | -54% | 0 | - | - | 16% of 372 | +77% |
| yes | 778 | 758 | -1% | -0% | 571 | -3% | -1% | 0 | - | - | 1% of 758 | +159601% |
