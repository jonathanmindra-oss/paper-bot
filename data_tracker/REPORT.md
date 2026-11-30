# Coin tracker

Updated 2026-11-30 05:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 460 (each once, at first sight)
- Scam filter: 288 pass, 172 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 30 | 18 | -27% | -12% | 0 | - | - | 0 | - | - | 15% of 20 | - |
| jup_trend | 335 | 259 | -2% | -0% | 0 | - | - | 0 | - | - | 0% of 259 | - |
| soltracker | 99 | 82 | +8% | -7% | 0 | - | - | 0 | - | - | 11% of 82 | - |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 460 | 355 | -1% | -0% | 0 | - | - | 0 | - | - | 3% of 357 | - |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 172 | 144 | +9% | -0% | 0 | - | - | 0 | - | - | 5% of 144 | - |
| pass | 288 | 211 | -7% | -1% | 0 | - | - | 0 | - | - | 2% of 213 | - |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 117 | 92 | +1% | -9% | 0 | - | - | 0 | - | - | 12% of 93 | - |
| yes | 343 | 263 | -1% | -0% | 0 | - | - | 0 | - | - | 0% of 264 | - |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 125 | 96 | +2% | -8% | 0 | - | - | 0 | - | - | 11% of 98 | - |
| yes | 335 | 259 | -2% | -0% | 0 | - | - | 0 | - | - | 0% of 259 | - |
