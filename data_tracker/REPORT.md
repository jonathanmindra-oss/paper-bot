# Coin tracker

Updated 2026-11-30 23:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1483 (each once, at first sight)
- Scam filter: 984 pass, 499 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 131 | 127 | -28% | -33% | 94 | -46% | -53% | 0 | - | - | 28% of 129 | +47% |
| jup_trend | 921 | 910 | -3% | -0% | 785 | -3% | -1% | 0 | - | - | 3% of 910 | +116098% |
| soltracker | 466 | 442 | -19% | -43% | 326 | -33% | -59% | 0 | - | - | 11% of 442 | +75% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1483 | 1445 | -10% | -1% | 1190 | -15% | -3% | 0 | - | - | 7% of 1447 | +76609% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 499 | 490 | -1% | -0% | 412 | -10% | -1% | 0 | - | - | 10% of 490 | +221223% |
| pass | 984 | 955 | -14% | -2% | 778 | -17% | -5% | 0 | - | - | 6% of 957 | +27% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 556 | 527 | -23% | -45% | 387 | -35% | -60% | 0 | - | - | 12% of 528 | +72% |
| yes | 927 | 918 | -2% | -0% | 803 | -5% | -1% | 0 | - | - | 4% of 919 | +113496% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 562 | 535 | -20% | -40% | 405 | -36% | -59% | 0 | - | - | 15% of 537 | +70% |
| yes | 921 | 910 | -3% | -0% | 785 | -3% | -1% | 0 | - | - | 3% of 910 | +116098% |
