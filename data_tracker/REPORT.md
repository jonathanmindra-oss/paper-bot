# Coin tracker

Updated 2026-12-01 02:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1604 (each once, at first sight)
- Scam filter: 1068 pass, 536 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 140 | 135 | -24% | -33% | 113 | -47% | -55% | 0 | - | - | 30% of 137 | +47% |
| jup_trend | 981 | 965 | -4% | -0% | 875 | -5% | -1% | 0 | - | - | 4% of 965 | +104158% |
| soltracker | 518 | 495 | -21% | -44% | 391 | -35% | -58% | 0 | - | - | 12% of 495 | +69% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1604 | 1560 | -11% | -1% | 1356 | -17% | -3% | 0 | - | - | 8% of 1562 | +67234% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 536 | 521 | -2% | -0% | 469 | -12% | -1% | 0 | - | - | 11% of 521 | +194340% |
| pass | 1068 | 1039 | -15% | -3% | 887 | -19% | -6% | 0 | - | - | 7% of 1041 | +28% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 617 | 590 | -25% | -47% | 466 | -37% | -59% | 0 | - | - | 13% of 591 | +67% |
| yes | 987 | 970 | -2% | -0% | 890 | -6% | -1% | 0 | - | - | 5% of 971 | +102403% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 623 | 595 | -21% | -43% | 481 | -37% | -58% | 0 | - | - | 16% of 597 | +65% |
| yes | 981 | 965 | -4% | -0% | 875 | -5% | -1% | 0 | - | - | 4% of 965 | +104158% |
