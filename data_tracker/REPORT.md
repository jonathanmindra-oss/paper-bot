# Coin tracker

Updated 2026-12-01 05:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1682 (each once, at first sight)
- Scam filter: 1124 pass, 558 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 149 | 144 | -25% | -34% | 129 | -47% | -55% | 23 | -45% | -66% | 31% of 146 | +50% |
| jup_trend | 1013 | 997 | -5% | -0% | 919 | -7% | -1% | 278 | -3% | +1% | 4% of 997 | +99173% |
| soltracker | 556 | 545 | -21% | -45% | 454 | -37% | -58% | 93 | -14% | -61% | 12% of 545 | +68% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1682 | 1651 | -11% | -1% | 1467 | -19% | -4% | 390 | -8% | -2% | 9% of 1653 | +62151% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 558 | 548 | -3% | -0% | 496 | -13% | -1% | 154 | +3% | +0% | 11% of 548 | +183763% |
| pass | 1124 | 1103 | -15% | -3% | 971 | -21% | -8% | 236 | -14% | -7% | 7% of 1105 | +30% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 668 | 652 | -25% | -48% | 543 | -39% | -60% | 107 | -19% | -62% | 13% of 653 | +66% |
| yes | 1014 | 999 | -2% | -0% | 924 | -7% | -1% | 283 | -3% | +1% | 6% of 1000 | +98636% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 669 | 654 | -22% | -44% | 548 | -38% | -58% | 112 | -18% | -61% | 16% of 656 | +65% |
| yes | 1013 | 997 | -5% | -0% | 919 | -7% | -1% | 278 | -3% | +1% | 4% of 997 | +99173% |
