# Coin tracker

Updated 2026-11-30 15:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1081 (each once, at first sight)
- Scam filter: 695 pass, 386 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 87 | 80 | -23% | -19% | 46 | -36% | -28% | 0 | - | - | 28% of 82 | +52% |
| jup_trend | 734 | 687 | -1% | -0% | 514 | -3% | -1% | 0 | - | - | 1% of 687 | +177299% |
| soltracker | 273 | 248 | -7% | -40% | 153 | -19% | -54% | 0 | - | - | 11% of 248 | +88% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1081 | 1003 | -4% | -1% | 704 | -9% | -2% | 0 | - | - | 6% of 1005 | +129471% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 386 | 359 | +3% | -0% | 253 | -4% | -1% | 0 | - | - | 9% of 359 | +360225% |
| pass | 695 | 644 | -8% | -1% | 451 | -11% | -3% | 0 | - | - | 4% of 646 | +23% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 328 | 299 | -13% | -40% | 181 | -25% | -55% | 0 | - | - | 12% of 300 | +82% |
| yes | 753 | 704 | -1% | -0% | 523 | -3% | -1% | 0 | - | - | 3% of 705 | +174250% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 347 | 316 | -11% | -36% | 190 | -23% | -50% | 0 | - | - | 15% of 318 | +81% |
| yes | 734 | 687 | -1% | -0% | 514 | -3% | -1% | 0 | - | - | 1% of 687 | +177299% |
