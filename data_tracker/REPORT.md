# Coin tracker

Updated 2026-11-30 12:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 910 (each once, at first sight)
- Scam filter: 582 pass, 328 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 74 | 62 | -27% | -19% | 32 | -30% | -18% | 0 | - | - | 28% of 64 | +56% |
| jup_trend | 635 | 586 | -1% | -0% | 381 | -4% | -1% | 0 | - | - | 1% of 586 | +239186% |
| soltracker | 213 | 207 | -3% | -36% | 106 | -6% | -48% | 0 | - | - | 11% of 207 | +94% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 910 | 845 | -3% | -1% | 513 | -5% | -2% | 0 | - | - | 5% of 847 | +177664% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 328 | 305 | +4% | -0% | 191 | -0% | -1% | 0 | - | - | 9% of 305 | +477142% |
| pass | 582 | 540 | -7% | -1% | 322 | -8% | -2% | 0 | - | - | 3% of 542 | +23% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 260 | 246 | -9% | -38% | 125 | -12% | -49% | 0 | - | - | 12% of 247 | +88% |
| yes | 650 | 599 | -1% | -0% | 388 | -3% | -1% | 0 | - | - | 2% of 600 | +234873% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 275 | 259 | -8% | -33% | 132 | -10% | -45% | 0 | - | - | 15% of 261 | +88% |
| yes | 635 | 586 | -1% | -0% | 381 | -4% | -1% | 0 | - | - | 1% of 586 | +239186% |
