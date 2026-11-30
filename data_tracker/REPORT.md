# Coin tracker

Updated 2026-11-30 20:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1347 (each once, at first sight)
- Scam filter: 883 pass, 464 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 115 | 104 | -27% | -21% | 80 | -44% | -51% | 0 | - | - | 30% of 106 | +52% |
| jup_trend | 872 | 835 | -2% | -0% | 694 | -3% | -1% | 0 | - | - | 2% of 835 | +131317% |
| soltracker | 382 | 367 | -17% | -47% | 248 | -28% | -58% | 0 | - | - | 11% of 367 | +86% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1347 | 1286 | -8% | -1% | 1010 | -12% | -3% | 0 | - | - | 7% of 1288 | +90257% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 464 | 445 | -0% | -0% | 361 | -10% | -1% | 0 | - | - | 9% of 445 | +252473% |
| pass | 883 | 841 | -12% | -2% | 649 | -14% | -4% | 0 | - | - | 5% of 843 | +25% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 458 | 434 | -21% | -48% | 299 | -32% | -59% | 0 | - | - | 12% of 435 | +78% |
| yes | 889 | 852 | -2% | -0% | 711 | -4% | -1% | 0 | - | - | 4% of 853 | +128180% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 475 | 451 | -19% | -44% | 316 | -32% | -58% | 0 | - | - | 15% of 453 | +79% |
| yes | 872 | 835 | -2% | -0% | 694 | -3% | -1% | 0 | - | - | 2% of 835 | +131317% |
