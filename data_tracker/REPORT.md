# Coin tracker

Updated 2026-11-30 12:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 922 (each once, at first sight)
- Scam filter: 590 pass, 332 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 74 | 62 | -27% | -19% | 34 | -32% | -22% | 0 | - | - | 28% of 64 | +55% |
| jup_trend | 637 | 586 | -1% | -0% | 381 | -4% | -1% | 0 | - | - | 1% of 586 | +239186% |
| soltracker | 223 | 207 | -3% | -36% | 106 | -6% | -48% | 0 | - | - | 11% of 207 | +94% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 922 | 845 | -3% | -1% | 515 | -6% | -2% | 0 | - | - | 5% of 847 | +176974% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 332 | 305 | +4% | -0% | 192 | -1% | -1% | 0 | - | - | 9% of 305 | +474657% |
| pass | 590 | 540 | -7% | -1% | 323 | -8% | -2% | 0 | - | - | 3% of 542 | +23% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 270 | 246 | -9% | -38% | 127 | -13% | -50% | 0 | - | - | 12% of 247 | +87% |
| yes | 652 | 599 | -1% | -0% | 388 | -3% | -1% | 0 | - | - | 2% of 600 | +234873% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 285 | 259 | -8% | -33% | 134 | -11% | -46% | 0 | - | - | 15% of 261 | +87% |
| yes | 637 | 586 | -1% | -0% | 381 | -4% | -1% | 0 | - | - | 1% of 586 | +239186% |
