# Coin tracker

Updated 2026-11-30 06:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 470 (each once, at first sight)
- Scam filter: 296 pass, 174 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 31 | 22 | -7% | -12% | 0 | - | - | 0 | - | - | 21% of 24 | - |
| jup_trend | 344 | 272 | -1% | -0% | 0 | - | - | 0 | - | - | 0% of 272 | - |
| soltracker | 99 | 82 | +8% | -7% | 0 | - | - | 0 | - | - | 11% of 82 | - |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 470 | 372 | +0% | -0% | 0 | - | - | 0 | - | - | 4% of 374 | - |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 174 | 149 | +12% | -0% | 0 | - | - | 0 | - | - | 5% of 149 | - |
| pass | 296 | 223 | -8% | -0% | 0 | - | - | 0 | - | - | 3% of 225 | - |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 117 | 95 | -1% | -10% | 0 | - | - | 0 | - | - | 14% of 96 | - |
| yes | 353 | 277 | +1% | -0% | 0 | - | - | 0 | - | - | 0% of 278 | - |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 126 | 100 | +5% | -8% | 0 | - | - | 0 | - | - | 13% of 102 | - |
| yes | 344 | 272 | -1% | -0% | 0 | - | - | 0 | - | - | 0% of 272 | - |
