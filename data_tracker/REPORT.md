# Coin tracker

Updated 2026-11-30 05:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 374 (each once, at first sight)
- Scam filter: 225 pass, 149 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 24 | 13 | -18% | -11% | 0 | - | - | 0 | - | - | 13% of 15 | - |
| jup_trend | 272 | 164 | -1% | +0% | 0 | - | - | 0 | - | - | 1% of 164 | - |
| soltracker | 82 | 67 | +19% | -3% | 0 | - | - | 0 | - | - | 7% of 67 | - |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 374 | 240 | +4% | -0% | 0 | - | - | 0 | - | - | 3% of 242 | - |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 149 | 104 | +18% | +0% | 0 | - | - | 0 | - | - | 3% of 104 | - |
| pass | 225 | 136 | -7% | -0% | 0 | - | - | 0 | - | - | 3% of 138 | - |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 96 | 73 | +12% | -6% | 0 | - | - | 0 | - | - | 9% of 74 | - |
| yes | 278 | 167 | +0% | +0% | 0 | - | - | 0 | - | - | 0% of 168 | - |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 102 | 76 | +15% | -3% | 0 | - | - | 0 | - | - | 8% of 78 | - |
| yes | 272 | 164 | -1% | +0% | 0 | - | - | 0 | - | - | 1% of 164 | - |
