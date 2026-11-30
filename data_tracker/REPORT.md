# Coin tracker

Updated 2026-11-30 08:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 666 (each once, at first sight)
- Scam filter: 430 pass, 236 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 45 | 38 | -11% | -9% | 0 | - | - | 0 | - | - | 18% of 40 | - |
| jup_trend | 488 | 412 | -1% | -0% | 0 | - | - | 0 | - | - | 0% of 412 | - |
| soltracker | 141 | 124 | +5% | -18% | 0 | - | - | 0 | - | - | 12% of 124 | - |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 666 | 567 | -0% | -0% | 0 | - | - | 0 | - | - | 4% of 569 | - |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 236 | 211 | +8% | -0% | 0 | - | - | 0 | - | - | 6% of 211 | - |
| pass | 430 | 356 | -5% | -1% | 0 | - | - | 0 | - | - | 3% of 358 | - |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 166 | 146 | -3% | -23% | 0 | - | - | 0 | - | - | 14% of 147 | - |
| yes | 500 | 421 | +1% | -0% | 0 | - | - | 0 | - | - | 0% of 422 | - |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 178 | 155 | +1% | -16% | 0 | - | - | 0 | - | - | 13% of 157 | - |
| yes | 488 | 412 | -1% | -0% | 0 | - | - | 0 | - | - | 0% of 412 | - |
