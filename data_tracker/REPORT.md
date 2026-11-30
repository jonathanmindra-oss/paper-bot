# Coin tracker

Updated 2026-11-30 10:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 767 (each once, at first sight)
- Scam filter: 497 pass, 270 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 52 | 43 | -17% | -12% | 13 | -21% | -13% | 0 | - | - | 20% of 45 | +51% |
| jup_trend | 551 | 501 | +0% | -0% | 152 | -3% | -1% | 0 | - | - | 0% of 501 | +6% |
| soltracker | 173 | 153 | -3% | -30% | 54 | +26% | -7% | 0 | - | - | 12% of 153 | +67% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 767 | 689 | -2% | -0% | 215 | +4% | -1% | 0 | - | - | 4% of 691 | +23% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 270 | 246 | +5% | -0% | 87 | +24% | -0% | 0 | - | - | 7% of 246 | +34% |
| pass | 497 | 443 | -5% | -1% | 128 | -9% | -2% | 0 | - | - | 2% of 445 | +16% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 204 | 179 | -9% | -34% | 60 | +17% | -12% | 0 | - | - | 13% of 180 | +65% |
| yes | 563 | 510 | +1% | -0% | 155 | -1% | -0% | 0 | - | - | 1% of 511 | +7% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 216 | 188 | -6% | -23% | 63 | +21% | -8% | 0 | - | - | 14% of 190 | +65% |
| yes | 551 | 501 | +0% | -0% | 152 | -3% | -1% | 0 | - | - | 0% of 501 | +6% |
