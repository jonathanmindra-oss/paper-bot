# Coin tracker

Updated 2026-11-30 09:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 749 (each once, at first sight)
- Scam filter: 485 pass, 264 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 52 | 43 | -17% | -12% | 12 | -31% | -15% | 0 | - | - | 20% of 45 | +44% |
| jup_trend | 543 | 493 | +0% | -0% | 144 | -2% | -0% | 0 | - | - | 0% of 493 | +6% |
| soltracker | 163 | 141 | -1% | -26% | 54 | +26% | -7% | 0 | - | - | 11% of 141 | +67% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 749 | 669 | -1% | -0% | 206 | +4% | -1% | 0 | - | - | 4% of 671 | +23% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 264 | 238 | +5% | -0% | 85 | +25% | -0% | 0 | - | - | 6% of 238 | +35% |
| pass | 485 | 431 | -5% | -1% | 121 | -10% | -2% | 0 | - | - | 2% of 433 | +15% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 194 | 167 | -7% | -33% | 59 | +19% | -9% | 0 | - | - | 12% of 168 | +66% |
| yes | 555 | 502 | +1% | -0% | 147 | -1% | -0% | 0 | - | - | 1% of 503 | +6% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 206 | 176 | -5% | -23% | 62 | +20% | -8% | 0 | - | - | 13% of 178 | +64% |
| yes | 543 | 493 | +0% | -0% | 144 | -2% | -0% | 0 | - | - | 0% of 493 | +6% |
