# Coin tracker

Updated 2026-11-30 13:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 932 (each once, at first sight)
- Scam filter: 598 pass, 334 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 75 | 68 | -21% | -19% | 36 | -31% | -22% | 0 | - | - | 26% of 70 | +52% |
| jup_trend | 646 | 609 | -1% | -0% | 391 | -3% | -1% | 0 | - | - | 1% of 609 | +233070% |
| soltracker | 223 | 213 | -4% | -36% | 115 | -11% | -52% | 0 | - | - | 11% of 213 | +98% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 932 | 879 | -3% | -1% | 536 | -7% | -2% | 0 | - | - | 5% of 881 | +170043% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 334 | 319 | +3% | -0% | 199 | -2% | -1% | 0 | - | - | 8% of 319 | +457966% |
| pass | 598 | 560 | -7% | -1% | 337 | -9% | -2% | 0 | - | - | 3% of 562 | +24% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 271 | 254 | -10% | -39% | 136 | -17% | -53% | 0 | - | - | 12% of 255 | +91% |
| yes | 661 | 625 | +0% | -0% | 400 | -3% | -1% | 0 | - | - | 2% of 626 | +227827% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 286 | 270 | -8% | -33% | 145 | -15% | -49% | 0 | - | - | 15% of 272 | +90% |
| yes | 646 | 609 | -1% | -0% | 391 | -3% | -1% | 0 | - | - | 1% of 609 | +233070% |
