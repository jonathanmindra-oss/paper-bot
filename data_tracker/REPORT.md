# Coin tracker

Updated 2026-11-30 14:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1072 (each once, at first sight)
- Scam filter: 688 pass, 384 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 83 | 77 | -23% | -19% | 43 | -33% | -27% | 0 | - | - | 28% of 79 | +52% |
| jup_trend | 728 | 669 | -1% | -0% | 493 | -3% | -1% | 0 | - | - | 1% of 669 | +184852% |
| soltracker | 273 | 248 | -7% | -40% | 141 | -16% | -50% | 0 | - | - | 11% of 248 | +87% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1072 | 982 | -4% | -1% | 669 | -8% | -2% | 0 | - | - | 5% of 984 | +136242% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 384 | 350 | +3% | -0% | 238 | -2% | -1% | 0 | - | - | 9% of 350 | +382923% |
| pass | 688 | 632 | -8% | -1% | 431 | -11% | -3% | 0 | - | - | 4% of 634 | +24% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 325 | 298 | -13% | -41% | 167 | -22% | -53% | 0 | - | - | 12% of 299 | +82% |
| yes | 747 | 684 | -1% | -0% | 502 | -3% | -1% | 0 | - | - | 3% of 685 | +181538% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 344 | 313 | -11% | -37% | 176 | -20% | -49% | 0 | - | - | 15% of 315 | +80% |
| yes | 728 | 669 | -1% | -0% | 493 | -3% | -1% | 0 | - | - | 1% of 669 | +184852% |
