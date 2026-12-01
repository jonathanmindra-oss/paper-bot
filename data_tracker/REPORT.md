# Coin tracker

Updated 2026-12-01 05:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1703 (each once, at first sight)
- Scam filter: 1139 pass, 564 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 152 | 147 | -26% | -34% | 129 | -47% | -55% | 28 | -42% | -65% | 30% of 149 | +50% |
| jup_trend | 1027 | 1010 | -5% | -0% | 929 | -7% | -1% | 329 | -3% | +1% | 4% of 1010 | +98106% |
| soltracker | 561 | 551 | -21% | -45% | 466 | -31% | -58% | 99 | -17% | -61% | 12% of 551 | +71% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1703 | 1672 | -11% | -1% | 1489 | -17% | -4% | 452 | -8% | -2% | 9% of 1674 | +61234% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 564 | 555 | -3% | -0% | 501 | -12% | -1% | 171 | +2% | +0% | 11% of 555 | +181931% |
| pass | 1139 | 1117 | -15% | -3% | 988 | -20% | -8% | 281 | -14% | -7% | 7% of 1119 | +31% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 675 | 662 | -25% | -49% | 556 | -34% | -60% | 115 | -22% | -62% | 13% of 663 | +69% |
| yes | 1028 | 1010 | -2% | -0% | 933 | -7% | -1% | 337 | -4% | +1% | 5% of 1011 | +97685% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 676 | 662 | -22% | -44% | 560 | -33% | -58% | 123 | -21% | -61% | 16% of 664 | +67% |
| yes | 1027 | 1010 | -5% | -0% | 929 | -7% | -1% | 329 | -3% | +1% | 4% of 1010 | +98106% |
