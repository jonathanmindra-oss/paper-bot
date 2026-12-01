# Coin tracker

Updated 2026-12-01 01:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1567 (each once, at first sight)
- Scam filter: 1043 pass, 524 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 139 | 131 | -27% | -25% | 105 | -46% | -51% | 0 | - | - | 29% of 133 | +44% |
| jup_trend | 968 | 949 | -4% | -0% | 847 | -5% | -1% | 0 | - | - | 4% of 949 | +107600% |
| soltracker | 495 | 477 | -20% | -44% | 367 | -35% | -59% | 0 | - | - | 12% of 477 | +71% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1567 | 1522 | -11% | -1% | 1299 | -16% | -3% | 0 | - | - | 8% of 1524 | +70183% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 524 | 508 | -2% | -0% | 448 | -12% | -1% | 0 | - | - | 10% of 508 | +203449% |
| pass | 1043 | 1014 | -15% | -2% | 851 | -18% | -6% | 0 | - | - | 7% of 1016 | +26% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 592 | 568 | -24% | -46% | 435 | -37% | -60% | 0 | - | - | 13% of 569 | +68% |
| yes | 975 | 954 | -3% | -0% | 864 | -6% | -1% | 0 | - | - | 5% of 955 | +105484% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 599 | 573 | -21% | -42% | 452 | -37% | -59% | 0 | - | - | 15% of 575 | +66% |
| yes | 968 | 949 | -4% | -0% | 847 | -5% | -1% | 0 | - | - | 4% of 949 | +107600% |
