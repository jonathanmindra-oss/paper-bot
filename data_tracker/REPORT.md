# Coin tracker

Updated 2026-11-30 10:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 799 (each once, at first sight)
- Scam filter: 514 pass, 285 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 54 | 48 | -21% | -16% | 18 | -31% | -20% | 0 | - | - | 22% of 50 | +38% |
| jup_trend | 569 | 524 | -0% | -0% | 233 | -3% | -1% | 0 | - | - | 0% of 524 | +8% |
| soltracker | 185 | 163 | -3% | -30% | 67 | +7% | -22% | 0 | - | - | 12% of 163 | +89% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 799 | 726 | -2% | -0% | 314 | -2% | -1% | 0 | - | - | 4% of 728 | +26% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 285 | 258 | +4% | -0% | 131 | +9% | -0% | 0 | - | - | 7% of 258 | +39% |
| pass | 514 | 468 | -5% | -1% | 183 | -10% | -2% | 0 | - | - | 3% of 470 | +17% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 218 | 192 | -9% | -35% | 77 | -1% | -24% | 0 | - | - | 13% of 193 | +86% |
| yes | 581 | 534 | +1% | -0% | 237 | -2% | -1% | 0 | - | - | 1% of 535 | +7% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 230 | 202 | -7% | -25% | 81 | +2% | -22% | 0 | - | - | 14% of 204 | +80% |
| yes | 569 | 524 | -0% | -0% | 233 | -3% | -1% | 0 | - | - | 0% of 524 | +8% |
