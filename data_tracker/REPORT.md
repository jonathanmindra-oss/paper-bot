# Coin tracker

Updated 2026-12-01 10:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1848 (each once, at first sight)
- Scam filter: 1239 pass, 609 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 183 | 173 | -25% | -28% | 145 | -47% | -63% | 51 | -49% | -66% | 29% of 175 | +55% |
| jup_trend | 1083 | 1077 | -4% | -0% | 1003 | -8% | -1% | 563 | -4% | +0% | 4% of 1077 | +90869% |
| soltracker | 622 | 602 | -21% | -45% | 551 | -34% | -59% | 173 | -25% | -61% | 12% of 602 | +68% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1848 | 1815 | -11% | -1% | 1663 | -19% | -6% | 778 | -11% | -3% | 9% of 1817 | +54832% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 609 | 601 | -4% | -0% | 553 | -13% | -1% | 276 | -6% | -0% | 11% of 601 | +164829% |
| pass | 1239 | 1214 | -15% | -3% | 1110 | -22% | -10% | 502 | -14% | -7% | 8% of 1216 | +32% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 759 | 733 | -24% | -49% | 660 | -37% | -60% | 205 | -29% | -62% | 14% of 734 | +66% |
| yes | 1089 | 1082 | -2% | -0% | 1003 | -7% | -1% | 573 | -5% | +0% | 5% of 1083 | +90869% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 765 | 738 | -21% | -44% | 660 | -36% | -59% | 215 | -30% | -62% | 16% of 740 | +66% |
| yes | 1083 | 1077 | -4% | -0% | 1003 | -8% | -1% | 563 | -4% | +0% | 4% of 1077 | +90869% |
