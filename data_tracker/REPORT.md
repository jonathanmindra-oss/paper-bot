# Coin tracker

Updated 2026-12-01 04:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1666 (each once, at first sight)
- Scam filter: 1112 pass, 554 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 147 | 140 | -24% | -29% | 127 | -47% | -55% | 16 | -39% | -71% | 31% of 142 | +48% |
| jup_trend | 1004 | 990 | -4% | -0% | 910 | -7% | -1% | 207 | -1% | +1% | 4% of 990 | +100154% |
| soltracker | 551 | 536 | -20% | -44% | 442 | -36% | -58% | 67 | -1% | -56% | 12% of 536 | +68% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1666 | 1631 | -11% | -1% | 1445 | -18% | -4% | 286 | -2% | -0% | 9% of 1633 | +63096% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 554 | 541 | -3% | -0% | 490 | -13% | -1% | 122 | +11% | +0% | 11% of 541 | +186013% |
| pass | 1112 | 1090 | -15% | -3% | 955 | -21% | -8% | 164 | -11% | -4% | 7% of 1092 | +29% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 661 | 637 | -24% | -47% | 527 | -38% | -59% | 76 | -9% | -59% | 13% of 638 | +66% |
| yes | 1005 | 994 | -2% | -0% | 918 | -6% | -1% | 210 | +1% | +1% | 5% of 995 | +99281% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 662 | 641 | -21% | -43% | 535 | -38% | -58% | 79 | -5% | -56% | 16% of 643 | +64% |
| yes | 1004 | 990 | -4% | -0% | 910 | -7% | -1% | 207 | -1% | +1% | 4% of 990 | +100154% |
