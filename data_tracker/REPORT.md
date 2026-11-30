# Coin tracker

Updated 2026-11-30 14:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1049 (each once, at first sight)
- Scam filter: 673 pass, 376 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 83 | 75 | -22% | -19% | 42 | -32% | -26% | 0 | - | - | 27% of 77 | +51% |
| jup_trend | 720 | 655 | -1% | -0% | 478 | -3% | -1% | 0 | - | - | 1% of 655 | +190652% |
| soltracker | 258 | 232 | -5% | -38% | 141 | -16% | -50% | 0 | - | - | 11% of 232 | +87% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1049 | 950 | -4% | -1% | 653 | -7% | -2% | 0 | - | - | 5% of 952 | +139580% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 376 | 339 | +4% | -0% | 232 | -2% | -1% | 0 | - | - | 9% of 339 | +392826% |
| pass | 673 | 611 | -8% | -1% | 421 | -10% | -3% | 0 | - | - | 4% of 613 | +24% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 310 | 281 | -11% | -39% | 165 | -21% | -52% | 0 | - | - | 12% of 282 | +83% |
| yes | 739 | 669 | -0% | -0% | 488 | -3% | -1% | 0 | - | - | 3% of 670 | +186746% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 329 | 295 | -9% | -34% | 175 | -20% | -49% | 0 | - | - | 15% of 297 | +80% |
| yes | 720 | 655 | -1% | -0% | 478 | -3% | -1% | 0 | - | - | 1% of 655 | +190652% |
