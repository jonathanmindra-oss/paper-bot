# Coin tracker

Updated 2026-12-01 00:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1535 (each once, at first sight)
- Scam filter: 1022 pass, 513 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 133 | 129 | -27% | -25% | 100 | -45% | -51% | 0 | - | - | 27% of 131 | +46% |
| jup_trend | 952 | 924 | -4% | -0% | 808 | -4% | -1% | 0 | - | - | 3% of 924 | +112793% |
| soltracker | 485 | 466 | -20% | -44% | 347 | -34% | -59% | 0 | - | - | 11% of 466 | +74% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1535 | 1484 | -10% | -1% | 1237 | -15% | -3% | 0 | - | - | 8% of 1486 | +73700% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 513 | 499 | -1% | -0% | 431 | -11% | -1% | 0 | - | - | 10% of 499 | +211473% |
| pass | 1022 | 985 | -15% | -2% | 806 | -17% | -6% | 0 | - | - | 6% of 987 | +27% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 577 | 556 | -23% | -46% | 413 | -36% | -60% | 0 | - | - | 12% of 557 | +71% |
| yes | 958 | 928 | -2% | -0% | 824 | -5% | -1% | 0 | - | - | 5% of 929 | +110604% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 583 | 560 | -21% | -42% | 429 | -36% | -59% | 0 | - | - | 15% of 562 | +69% |
| yes | 952 | 924 | -4% | -0% | 808 | -4% | -1% | 0 | - | - | 3% of 924 | +112793% |
