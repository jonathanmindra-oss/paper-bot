# Coin tracker

Updated 2026-11-30 15:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1128 (each once, at first sight)
- Scam filter: 731 pass, 397 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 93 | 82 | -24% | -19% | 50 | -37% | -28% | 0 | - | - | 30% of 84 | +49% |
| jup_trend | 756 | 729 | -0% | -0% | 543 | -3% | -1% | 0 | - | - | 1% of 729 | +167831% |
| soltracker | 292 | 273 | -10% | -42% | 163 | -17% | -54% | 0 | - | - | 11% of 273 | +89% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1128 | 1072 | -4% | -1% | 747 | -8% | -2% | 0 | - | - | 6% of 1074 | +122020% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 397 | 385 | +2% | -0% | 264 | -3% | -1% | 0 | - | - | 9% of 385 | +345217% |
| pass | 731 | 687 | -8% | -1% | 483 | -11% | -3% | 0 | - | - | 4% of 689 | +24% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 350 | 325 | -15% | -43% | 193 | -22% | -55% | 0 | - | - | 12% of 326 | +83% |
| yes | 778 | 747 | +0% | -0% | 554 | -3% | -1% | 0 | - | - | 3% of 748 | +164499% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 372 | 343 | -13% | -38% | 204 | -21% | -50% | 0 | - | - | 16% of 345 | +81% |
| yes | 756 | 729 | -0% | -0% | 543 | -3% | -1% | 0 | - | - | 1% of 729 | +167831% |
