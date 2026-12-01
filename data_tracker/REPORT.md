# Coin tracker

Updated 2026-12-01 05:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1705 (each once, at first sight)
- Scam filter: 1141 pass, 564 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 153 | 147 | -26% | -34% | 129 | -47% | -55% | 28 | -42% | -65% | 30% of 149 | +50% |
| jup_trend | 1028 | 1011 | -5% | -0% | 929 | -7% | -1% | 339 | -4% | +1% | 4% of 1011 | +98106% |
| soltracker | 561 | 556 | -21% | -45% | 466 | -31% | -58% | 99 | -17% | -61% | 12% of 556 | +71% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1705 | 1678 | -12% | -1% | 1489 | -17% | -4% | 462 | -8% | -2% | 9% of 1680 | +61234% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 564 | 558 | -4% | -0% | 501 | -12% | -1% | 172 | +2% | +0% | 11% of 558 | +181931% |
| pass | 1141 | 1120 | -15% | -3% | 988 | -20% | -8% | 290 | -14% | -6% | 7% of 1122 | +31% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 676 | 667 | -25% | -49% | 556 | -34% | -60% | 116 | -22% | -62% | 13% of 668 | +69% |
| yes | 1029 | 1011 | -2% | -0% | 933 | -7% | -1% | 346 | -4% | +1% | 5% of 1012 | +97685% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 677 | 667 | -22% | -44% | 560 | -33% | -58% | 123 | -21% | -61% | 16% of 669 | +67% |
| yes | 1028 | 1011 | -5% | -0% | 929 | -7% | -1% | 339 | -4% | +1% | 4% of 1011 | +98106% |
