# Coin tracker

Updated 2026-11-30 09:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 709 (each once, at first sight)
- Scam filter: 455 pass, 254 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 49 | 42 | -15% | -11% | 0 | - | - | 0 | - | - | 18% of 44 | - |
| jup_trend | 516 | 444 | -1% | -0% | 0 | - | - | 0 | - | - | 0% of 444 | - |
| soltracker | 153 | 132 | +2% | -23% | 0 | - | - | 0 | - | - | 11% of 132 | - |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 709 | 610 | -1% | -0% | 0 | - | - | 0 | - | - | 4% of 612 | - |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 254 | 222 | +7% | -0% | 0 | - | - | 0 | - | - | 6% of 222 | - |
| pass | 455 | 388 | -5% | -1% | 0 | - | - | 0 | - | - | 2% of 390 | - |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 183 | 155 | -5% | -26% | 0 | - | - | 0 | - | - | 13% of 156 | - |
| yes | 526 | 455 | +1% | -0% | 0 | - | - | 0 | - | - | 1% of 456 | - |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 193 | 166 | -2% | -20% | 0 | - | - | 0 | - | - | 13% of 168 | - |
| yes | 516 | 444 | -1% | -0% | 0 | - | - | 0 | - | - | 0% of 444 | - |
