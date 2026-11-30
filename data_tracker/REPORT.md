# Coin tracker

Updated 2026-11-30 15:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1110 (each once, at first sight)
- Scam filter: 718 pass, 392 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 92 | 81 | -23% | -19% | 50 | -37% | -28% | 0 | - | - | 29% of 83 | +49% |
| jup_trend | 752 | 728 | -0% | -0% | 537 | -3% | -1% | 0 | - | - | 1% of 728 | +169706% |
| soltracker | 279 | 273 | -10% | -42% | 163 | -17% | -54% | 0 | - | - | 11% of 273 | +89% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1110 | 1070 | -4% | -1% | 741 | -8% | -2% | 0 | - | - | 6% of 1072 | +123008% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 392 | 384 | +2% | -0% | 263 | -3% | -1% | 0 | - | - | 9% of 384 | +346530% |
| pass | 718 | 686 | -8% | -1% | 478 | -11% | -3% | 0 | - | - | 4% of 688 | +24% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 336 | 324 | -15% | -43% | 193 | -22% | -55% | 0 | - | - | 12% of 325 | +83% |
| yes | 774 | 746 | +0% | -0% | 548 | -3% | -1% | 0 | - | - | 3% of 747 | +166301% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 358 | 342 | -13% | -38% | 204 | -21% | -50% | 0 | - | - | 15% of 344 | +81% |
| yes | 752 | 728 | -0% | -0% | 537 | -3% | -1% | 0 | - | - | 1% of 728 | +169706% |
