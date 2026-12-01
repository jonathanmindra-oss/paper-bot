# Coin tracker

Updated 2026-12-01 05:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1698 (each once, at first sight)
- Scam filter: 1136 pass, 562 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 151 | 145 | -25% | -34% | 129 | -47% | -55% | 25 | -44% | -66% | 31% of 147 | +50% |
| jup_trend | 1023 | 1005 | -5% | -0% | 924 | -7% | -1% | 309 | -4% | +0% | 4% of 1005 | +98637% |
| soltracker | 561 | 551 | -21% | -45% | 466 | -31% | -58% | 93 | -14% | -61% | 12% of 551 | +71% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1698 | 1665 | -11% | -1% | 1484 | -17% | -4% | 423 | -8% | -2% | 9% of 1667 | +61441% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 562 | 554 | -3% | -0% | 499 | -12% | -1% | 163 | +3% | +0% | 11% of 554 | +182660% |
| pass | 1136 | 1111 | -15% | -3% | 985 | -20% | -8% | 260 | -14% | -7% | 7% of 1113 | +31% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 675 | 660 | -25% | -48% | 556 | -34% | -60% | 108 | -19% | -62% | 13% of 661 | +69% |
| yes | 1023 | 1005 | -2% | -0% | 928 | -7% | -1% | 315 | -4% | +0% | 5% of 1006 | +98211% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 675 | 660 | -22% | -44% | 560 | -33% | -58% | 114 | -18% | -61% | 16% of 662 | +67% |
| yes | 1023 | 1005 | -5% | -0% | 924 | -7% | -1% | 309 | -4% | +0% | 4% of 1005 | +98637% |
