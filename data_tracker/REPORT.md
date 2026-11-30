# Coin tracker

Updated 2026-11-30 15:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1083 (each once, at first sight)
- Scam filter: 696 pass, 387 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 87 | 80 | -23% | -19% | 47 | -36% | -27% | 0 | - | - | 28% of 82 | +50% |
| jup_trend | 736 | 694 | -0% | -0% | 516 | -3% | -1% | 0 | - | - | 1% of 694 | +176612% |
| soltracker | 273 | 248 | -7% | -40% | 153 | -19% | -54% | 0 | - | - | 12% of 248 | +88% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1083 | 1010 | -4% | -1% | 707 | -9% | -2% | 0 | - | - | 6% of 1012 | +128921% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 387 | 361 | +3% | -0% | 254 | -4% | -1% | 0 | - | - | 9% of 361 | +358807% |
| pass | 696 | 649 | -7% | -1% | 453 | -11% | -3% | 0 | - | - | 4% of 651 | +23% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 328 | 299 | -13% | -40% | 182 | -25% | -55% | 0 | - | - | 12% of 300 | +82% |
| yes | 755 | 711 | +0% | -0% | 525 | -3% | -1% | 0 | - | - | 3% of 712 | +173586% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 347 | 316 | -11% | -36% | 191 | -23% | -50% | 0 | - | - | 16% of 318 | +81% |
| yes | 736 | 694 | -0% | -0% | 516 | -3% | -1% | 0 | - | - | 1% of 694 | +176612% |
