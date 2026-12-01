# Coin tracker

Updated 2026-12-01 04:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1655 (each once, at first sight)
- Scam filter: 1106 pass, 549 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 146 | 140 | -24% | -29% | 126 | -47% | -58% | 14 | -34% | -71% | 31% of 142 | +48% |
| jup_trend | 999 | 989 | -4% | -0% | 905 | -6% | -1% | 178 | +0% | +2% | 4% of 989 | +100707% |
| soltracker | 545 | 530 | -20% | -45% | 432 | -36% | -58% | 67 | -1% | -56% | 12% of 530 | +69% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1655 | 1624 | -11% | -1% | 1430 | -18% | -4% | 255 | -1% | -0% | 9% of 1626 | +63758% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 549 | 540 | -3% | -0% | 488 | -13% | -1% | 110 | +14% | +1% | 11% of 540 | +186775% |
| pass | 1106 | 1084 | -15% | -3% | 942 | -20% | -7% | 145 | -12% | -4% | 7% of 1086 | +30% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 654 | 631 | -24% | -47% | 517 | -38% | -60% | 75 | -8% | -58% | 13% of 632 | +67% |
| yes | 1001 | 993 | -2% | -0% | 913 | -6% | -1% | 180 | +2% | +2% | 5% of 994 | +99824% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 656 | 635 | -21% | -43% | 525 | -37% | -58% | 77 | -4% | -56% | 16% of 637 | +65% |
| yes | 999 | 989 | -4% | -0% | 905 | -6% | -1% | 178 | +0% | +2% | 4% of 989 | +100707% |
