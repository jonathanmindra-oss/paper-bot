# Coin tracker

Updated 2026-11-30 13:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 930 (each once, at first sight)
- Scam filter: 596 pass, 334 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 75 | 64 | -21% | -19% | 36 | -31% | -22% | 0 | - | - | 27% of 66 | +52% |
| jup_trend | 644 | 603 | -1% | -0% | 389 | -3% | -1% | 0 | - | - | 1% of 603 | +234268% |
| soltracker | 223 | 207 | -3% | -36% | 115 | -11% | -52% | 0 | - | - | 12% of 207 | +98% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 930 | 863 | -3% | -1% | 534 | -7% | -2% | 0 | - | - | 5% of 865 | +170680% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 334 | 312 | +4% | -0% | 199 | -2% | -1% | 0 | - | - | 9% of 312 | +457966% |
| pass | 596 | 551 | -6% | -1% | 335 | -9% | -2% | 0 | - | - | 3% of 553 | +24% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 271 | 246 | -9% | -38% | 136 | -17% | -53% | 0 | - | - | 13% of 247 | +91% |
| yes | 659 | 617 | +0% | -0% | 398 | -3% | -1% | 0 | - | - | 2% of 618 | +228972% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 286 | 260 | -7% | -33% | 145 | -15% | -49% | 0 | - | - | 15% of 262 | +90% |
| yes | 644 | 603 | -1% | -0% | 389 | -3% | -1% | 0 | - | - | 1% of 603 | +234268% |
