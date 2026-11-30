# Coin tracker

Updated 2026-11-30 09:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 728 (each once, at first sight)
- Scam filter: 470 pass, 258 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 50 | 42 | -15% | -11% | 1 | -13% | -13% | 0 | - | - | 18% of 44 | +17% |
| jup_trend | 524 | 466 | -0% | -0% | 6 | -3% | -1% | 0 | - | - | 0% of 466 | +3% |
| soltracker | 163 | 141 | -1% | -26% | 54 | +26% | -7% | 0 | - | - | 11% of 141 | +67% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 728 | 641 | -1% | -0% | 60 | +23% | -4% | 0 | - | - | 4% of 643 | +61% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 258 | 230 | +6% | -0% | 22 | +92% | +0% | 0 | - | - | 6% of 230 | +126% |
| pass | 470 | 411 | -5% | -1% | 38 | -16% | -9% | 0 | - | - | 2% of 413 | +23% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 193 | 165 | -7% | -31% | 54 | +26% | -7% | 0 | - | - | 13% of 166 | +67% |
| yes | 535 | 476 | +1% | -0% | 6 | -3% | -1% | 0 | - | - | 1% of 477 | +3% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 204 | 175 | -4% | -23% | 54 | +26% | -7% | 0 | - | - | 13% of 177 | +67% |
| yes | 524 | 466 | -0% | -0% | 6 | -3% | -1% | 0 | - | - | 0% of 466 | +3% |
