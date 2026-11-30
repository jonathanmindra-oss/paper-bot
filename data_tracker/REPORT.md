# Coin tracker

Updated 2026-11-30 11:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 820 (each once, at first sight)
- Scam filter: 524 pass, 296 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 58 | 50 | -21% | -16% | 22 | -37% | -37% | 0 | - | - | 23% of 52 | +67% |
| jup_trend | 573 | 551 | -0% | -0% | 272 | -3% | -1% | 0 | - | - | 0% of 551 | +8% |
| soltracker | 198 | 173 | -5% | -31% | 82 | -5% | -30% | 0 | - | - | 12% of 173 | +88% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 820 | 765 | -3% | -0% | 372 | -5% | -1% | 0 | - | - | 4% of 767 | +29% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 296 | 270 | +3% | -0% | 149 | +4% | -1% | 0 | - | - | 8% of 270 | +45% |
| pass | 524 | 495 | -6% | -1% | 223 | -12% | -2% | 0 | - | - | 2% of 497 | +18% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 232 | 203 | -11% | -35% | 95 | -12% | -47% | 0 | - | - | 13% of 204 | +85% |
| yes | 588 | 562 | +0% | -0% | 277 | -3% | -1% | 0 | - | - | 1% of 563 | +9% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 247 | 214 | -9% | -28% | 100 | -11% | -30% | 0 | - | - | 15% of 216 | +86% |
| yes | 573 | 551 | -0% | -0% | 272 | -3% | -1% | 0 | - | - | 0% of 551 | +8% |
