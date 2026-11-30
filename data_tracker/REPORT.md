# Coin tracker

Updated 2026-11-30 14:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1027 (each once, at first sight)
- Scam filter: 659 pass, 368 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 82 | 73 | -22% | -19% | 42 | -32% | -26% | 0 | - | - | 28% of 75 | +51% |
| jup_trend | 699 | 649 | -1% | -0% | 447 | -3% | -1% | 0 | - | - | 1% of 649 | +203872% |
| soltracker | 258 | 232 | -5% | -38% | 132 | -14% | -50% | 0 | - | - | 11% of 232 | +91% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1027 | 942 | -4% | -1% | 613 | -7% | -2% | 0 | - | - | 5% of 944 | +148686% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 368 | 337 | +4% | -0% | 224 | -1% | -1% | 0 | - | - | 9% of 337 | +406855% |
| pass | 659 | 605 | -8% | -1% | 389 | -10% | -3% | 0 | - | - | 3% of 607 | +23% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 310 | 279 | -11% | -40% | 155 | -20% | -53% | 0 | - | - | 12% of 280 | +85% |
| yes | 717 | 663 | -0% | -0% | 458 | -3% | -1% | 0 | - | - | 3% of 664 | +198977% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 328 | 293 | -9% | -35% | 166 | -18% | -48% | 0 | - | - | 15% of 295 | +83% |
| yes | 699 | 649 | -1% | -0% | 447 | -3% | -1% | 0 | - | - | 1% of 649 | +203872% |
