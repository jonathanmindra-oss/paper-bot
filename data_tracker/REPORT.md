# Coin tracker

Updated 2026-12-01 06:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1715 (each once, at first sight)
- Scam filter: 1149 pass, 566 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 153 | 147 | -26% | -34% | 130 | -47% | -55% | 28 | -42% | -65% | 30% of 149 | +50% |
| jup_trend | 1031 | 1012 | -5% | -0% | 930 | -7% | -1% | 339 | -4% | +1% | 4% of 1012 | +98000% |
| soltracker | 568 | 556 | -21% | -45% | 477 | -31% | -58% | 99 | -17% | -61% | 12% of 556 | +69% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1715 | 1679 | -12% | -1% | 1502 | -17% | -4% | 462 | -8% | -2% | 9% of 1681 | +60705% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 566 | 558 | -4% | -0% | 505 | -12% | -1% | 172 | +2% | +0% | 11% of 558 | +180490% |
| pass | 1149 | 1121 | -15% | -3% | 997 | -20% | -8% | 290 | -14% | -6% | 7% of 1123 | +31% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 684 | 667 | -25% | -49% | 567 | -34% | -60% | 116 | -22% | -62% | 13% of 668 | +67% |
| yes | 1031 | 1012 | -2% | -0% | 935 | -7% | -1% | 346 | -4% | +1% | 5% of 1013 | +97476% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 684 | 667 | -22% | -44% | 572 | -34% | -58% | 123 | -21% | -61% | 16% of 669 | +66% |
| yes | 1031 | 1012 | -5% | -0% | 930 | -7% | -1% | 339 | -4% | +1% | 4% of 1012 | +98000% |
