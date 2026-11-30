# Coin tracker

Updated 2026-11-30 18:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1224 (each once, at first sight)
- Scam filter: 802 pass, 422 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 100 | 93 | -26% | -20% | 66 | -44% | -50% | 0 | - | - | 29% of 95 | +51% |
| jup_trend | 795 | 779 | -1% | -0% | 605 | -4% | -1% | 0 | - | - | 1% of 779 | +150632% |
| soltracker | 347 | 326 | -15% | -46% | 207 | -25% | -58% | 0 | - | - | 11% of 326 | +89% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1224 | 1183 | -6% | -1% | 867 | -11% | -2% | 0 | - | - | 6% of 1185 | +105137% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 422 | 410 | +1% | -0% | 313 | -8% | -1% | 0 | - | - | 9% of 410 | +291183% |
| pass | 802 | 773 | -11% | -2% | 554 | -13% | -4% | 0 | - | - | 4% of 775 | +24% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 412 | 385 | -19% | -47% | 248 | -29% | -59% | 0 | - | - | 12% of 386 | +81% |
| yes | 812 | 798 | -1% | -0% | 619 | -4% | -1% | 0 | - | - | 3% of 799 | +147227% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 429 | 404 | -17% | -43% | 262 | -29% | -58% | 0 | - | - | 15% of 406 | +81% |
| yes | 795 | 779 | -1% | -0% | 605 | -4% | -1% | 0 | - | - | 1% of 779 | +150632% |
