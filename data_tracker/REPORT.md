# Coin tracker

Updated 2026-11-30 14:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1056 (each once, at first sight)
- Scam filter: 677 pass, 379 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 83 | 76 | -23% | -19% | 43 | -33% | -27% | 0 | - | - | 28% of 78 | +52% |
| jup_trend | 727 | 658 | -1% | -0% | 488 | -3% | -1% | 0 | - | - | 1% of 658 | +186745% |
| soltracker | 258 | 232 | -5% | -38% | 141 | -16% | -50% | 0 | - | - | 11% of 232 | +87% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1056 | 954 | -4% | -1% | 664 | -7% | -2% | 0 | - | - | 5% of 956 | +137268% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 379 | 341 | +4% | -0% | 236 | -2% | -1% | 0 | - | - | 9% of 341 | +386168% |
| pass | 677 | 613 | -8% | -1% | 428 | -10% | -3% | 0 | - | - | 4% of 615 | +24% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 310 | 281 | -11% | -39% | 165 | -21% | -52% | 0 | - | - | 12% of 282 | +83% |
| yes | 746 | 673 | -1% | -0% | 499 | -3% | -1% | 0 | - | - | 3% of 674 | +182630% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 329 | 296 | -9% | -34% | 176 | -20% | -49% | 0 | - | - | 15% of 298 | +80% |
| yes | 727 | 658 | -1% | -0% | 488 | -3% | -1% | 0 | - | - | 1% of 658 | +186745% |
