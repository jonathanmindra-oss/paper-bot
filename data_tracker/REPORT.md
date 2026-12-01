# Coin tracker

Updated 2026-12-01 05:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1702 (each once, at first sight)
- Scam filter: 1139 pass, 563 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 152 | 146 | -26% | -34% | 129 | -47% | -55% | 28 | -42% | -65% | 30% of 148 | +50% |
| jup_trend | 1026 | 1008 | -5% | -0% | 926 | -7% | -1% | 323 | -4% | +1% | 4% of 1008 | +98424% |
| soltracker | 561 | 551 | -21% | -45% | 466 | -31% | -58% | 99 | -17% | -61% | 12% of 551 | +71% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1702 | 1669 | -11% | -1% | 1486 | -17% | -4% | 446 | -8% | -2% | 9% of 1671 | +61358% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 563 | 555 | -3% | -0% | 500 | -12% | -1% | 170 | +2% | +0% | 11% of 555 | +182295% |
| pass | 1139 | 1114 | -15% | -3% | 986 | -20% | -8% | 276 | -14% | -7% | 7% of 1116 | +31% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 675 | 661 | -25% | -49% | 556 | -34% | -60% | 115 | -22% | -62% | 13% of 662 | +69% |
| yes | 1027 | 1008 | -2% | -0% | 930 | -7% | -1% | 331 | -4% | +0% | 5% of 1009 | +98000% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 676 | 661 | -22% | -44% | 560 | -33% | -58% | 123 | -21% | -61% | 16% of 663 | +67% |
| yes | 1026 | 1008 | -5% | -0% | 926 | -7% | -1% | 323 | -4% | +1% | 4% of 1008 | +98424% |
