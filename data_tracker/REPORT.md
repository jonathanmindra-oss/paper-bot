# Coin tracker

Updated 2026-12-01 05:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1699 (each once, at first sight)
- Scam filter: 1137 pass, 562 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 151 | 145 | -25% | -34% | 129 | -47% | -55% | 27 | -43% | -66% | 31% of 147 | +50% |
| jup_trend | 1024 | 1005 | -5% | -0% | 924 | -7% | -1% | 319 | -4% | +1% | 4% of 1005 | +98637% |
| soltracker | 561 | 551 | -21% | -45% | 466 | -31% | -58% | 99 | -17% | -61% | 12% of 551 | +71% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1699 | 1665 | -11% | -1% | 1484 | -17% | -4% | 441 | -8% | -2% | 9% of 1667 | +61441% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 562 | 554 | -3% | -0% | 499 | -12% | -1% | 167 | +2% | +0% | 11% of 554 | +182660% |
| pass | 1137 | 1111 | -15% | -3% | 985 | -20% | -8% | 274 | -15% | -7% | 7% of 1113 | +31% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 675 | 660 | -25% | -48% | 556 | -34% | -60% | 115 | -22% | -62% | 13% of 661 | +69% |
| yes | 1024 | 1005 | -2% | -0% | 928 | -7% | -1% | 326 | -4% | +0% | 5% of 1006 | +98211% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 675 | 660 | -22% | -44% | 560 | -33% | -58% | 122 | -21% | -61% | 16% of 662 | +67% |
| yes | 1024 | 1005 | -5% | -0% | 924 | -7% | -1% | 319 | -4% | +1% | 4% of 1005 | +98637% |
