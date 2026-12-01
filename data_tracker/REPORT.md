# Coin tracker

Updated 2026-12-01 02:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1578 (each once, at first sight)
- Scam filter: 1051 pass, 527 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 140 | 134 | -23% | -29% | 112 | -47% | -53% | 0 | - | - | 29% of 136 | +47% |
| jup_trend | 973 | 964 | -4% | -0% | 865 | -5% | -1% | 0 | - | - | 4% of 964 | +105361% |
| soltracker | 500 | 495 | -21% | -44% | 382 | -35% | -58% | 0 | - | - | 12% of 495 | +70% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1578 | 1558 | -11% | -1% | 1337 | -16% | -3% | 0 | - | - | 8% of 1560 | +68189% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 527 | 519 | -2% | -0% | 463 | -12% | -1% | 0 | - | - | 11% of 519 | +196858% |
| pass | 1051 | 1039 | -15% | -3% | 874 | -19% | -6% | 0 | - | - | 7% of 1041 | +27% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 598 | 589 | -25% | -47% | 454 | -36% | -59% | 0 | - | - | 13% of 590 | +68% |
| yes | 980 | 969 | -2% | -0% | 883 | -6% | -1% | 0 | - | - | 5% of 970 | +103214% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 605 | 594 | -21% | -43% | 472 | -37% | -58% | 0 | - | - | 15% of 596 | +66% |
| yes | 973 | 964 | -4% | -0% | 865 | -5% | -1% | 0 | - | - | 4% of 964 | +105361% |
