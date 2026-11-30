# Coin tracker

Updated 2026-11-30 14:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1042 (each once, at first sight)
- Scam filter: 667 pass, 375 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 83 | 75 | -22% | -19% | 42 | -32% | -26% | 0 | - | - | 27% of 77 | +51% |
| jup_trend | 713 | 655 | -1% | -0% | 466 | -3% | -1% | 0 | - | - | 1% of 655 | +195561% |
| soltracker | 258 | 232 | -5% | -38% | 141 | -16% | -50% | 0 | - | - | 11% of 232 | +87% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1042 | 950 | -4% | -1% | 641 | -7% | -2% | 0 | - | - | 5% of 952 | +142192% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 375 | 339 | +4% | -0% | 230 | -2% | -1% | 0 | - | - | 9% of 339 | +396242% |
| pass | 667 | 611 | -8% | -1% | 411 | -11% | -3% | 0 | - | - | 4% of 613 | +24% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 310 | 281 | -11% | -39% | 165 | -21% | -52% | 0 | - | - | 12% of 282 | +83% |
| yes | 732 | 669 | -0% | -0% | 476 | -3% | -1% | 0 | - | - | 3% of 670 | +191453% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 329 | 295 | -9% | -34% | 175 | -20% | -49% | 0 | - | - | 15% of 297 | +80% |
| yes | 713 | 655 | -1% | -0% | 466 | -3% | -1% | 0 | - | - | 1% of 655 | +195561% |
