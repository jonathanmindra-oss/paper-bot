# Coin tracker

Updated 2026-12-01 05:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1691 (each once, at first sight)
- Scam filter: 1131 pass, 560 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 151 | 144 | -25% | -34% | 129 | -47% | -55% | 23 | -45% | -66% | 31% of 146 | +50% |
| jup_trend | 1021 | 999 | -5% | -0% | 920 | -7% | -1% | 281 | -4% | +1% | 4% of 999 | +99065% |
| soltracker | 556 | 545 | -21% | -45% | 454 | -37% | -58% | 93 | -14% | -61% | 12% of 545 | +68% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1691 | 1653 | -11% | -1% | 1468 | -19% | -4% | 393 | -8% | -2% | 9% of 1655 | +62109% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 560 | 549 | -3% | -0% | 497 | -13% | -1% | 155 | +3% | +0% | 11% of 549 | +183394% |
| pass | 1131 | 1104 | -15% | -3% | 971 | -21% | -8% | 238 | -14% | -7% | 7% of 1106 | +30% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 670 | 653 | -25% | -47% | 543 | -39% | -60% | 107 | -19% | -62% | 13% of 654 | +66% |
| yes | 1021 | 1000 | -2% | -0% | 925 | -6% | -1% | 286 | -4% | +1% | 5% of 1001 | +98529% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 670 | 654 | -22% | -44% | 548 | -38% | -58% | 112 | -18% | -61% | 16% of 656 | +65% |
| yes | 1021 | 999 | -5% | -0% | 920 | -7% | -1% | 281 | -4% | +1% | 4% of 999 | +99065% |
