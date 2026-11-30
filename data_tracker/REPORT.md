# Coin tracker

Updated 2026-11-30 12:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 924 (each once, at first sight)
- Scam filter: 591 pass, 333 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 74 | 63 | -21% | -19% | 34 | -32% | -22% | 0 | - | - | 28% of 65 | +55% |
| jup_trend | 639 | 591 | -1% | -0% | 385 | -3% | -1% | 0 | - | - | 1% of 591 | +236702% |
| soltracker | 223 | 207 | -3% | -36% | 115 | -11% | -52% | 0 | - | - | 11% of 207 | +98% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 924 | 851 | -3% | -1% | 528 | -7% | -2% | 0 | - | - | 5% of 853 | +172620% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 333 | 308 | +4% | -0% | 196 | -2% | -1% | 0 | - | - | 8% of 308 | +464976% |
| pass | 591 | 543 | -6% | -1% | 332 | -9% | -2% | 0 | - | - | 3% of 545 | +24% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 271 | 246 | -9% | -38% | 136 | -17% | -53% | 0 | - | - | 12% of 247 | +91% |
| yes | 653 | 605 | +0% | -0% | 392 | -3% | -1% | 0 | - | - | 2% of 606 | +232476% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 285 | 260 | -7% | -33% | 143 | -15% | -49% | 0 | - | - | 15% of 262 | +91% |
| yes | 639 | 591 | -1% | -0% | 385 | -3% | -1% | 0 | - | - | 1% of 591 | +236702% |
