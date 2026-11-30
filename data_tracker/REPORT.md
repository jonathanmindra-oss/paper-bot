# Coin tracker

Updated 2026-11-30 09:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 739 (each once, at first sight)
- Scam filter: 478 pass, 261 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 51 | 43 | -17% | -12% | 5 | -39% | -17% | 0 | - | - | 20% of 45 | +54% |
| jup_trend | 534 | 488 | +0% | -0% | 103 | -3% | -1% | 0 | - | - | 0% of 488 | +4% |
| soltracker | 163 | 141 | -1% | -26% | 54 | +26% | -7% | 0 | - | - | 11% of 141 | +67% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 739 | 664 | -1% | -0% | 161 | +6% | -1% | 0 | - | - | 4% of 666 | +26% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 261 | 236 | +5% | -0% | 65 | +30% | -0% | 0 | - | - | 6% of 236 | +43% |
| pass | 478 | 428 | -5% | -1% | 96 | -11% | -2% | 0 | - | - | 2% of 430 | +15% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 194 | 165 | -7% | -31% | 57 | +22% | -8% | 0 | - | - | 13% of 166 | +68% |
| yes | 545 | 499 | +1% | -0% | 104 | -3% | -1% | 0 | - | - | 1% of 500 | +4% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 205 | 176 | -5% | -23% | 58 | +21% | -9% | 0 | - | - | 13% of 178 | +67% |
| yes | 534 | 488 | +0% | -0% | 103 | -3% | -1% | 0 | - | - | 0% of 488 | +4% |
