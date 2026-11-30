# Coin tracker

Updated 2026-11-30 20:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1358 (each once, at first sight)
- Scam filter: 889 pass, 469 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 115 | 104 | -27% | -21% | 80 | -44% | -51% | 0 | - | - | 30% of 106 | +52% |
| jup_trend | 875 | 835 | -2% | -0% | 705 | -3% | -1% | 0 | - | - | 2% of 835 | +129269% |
| soltracker | 391 | 367 | -17% | -47% | 258 | -29% | -58% | 0 | - | - | 11% of 367 | +84% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1358 | 1286 | -8% | -1% | 1031 | -12% | -3% | 0 | - | - | 7% of 1288 | +88419% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 469 | 445 | -0% | -0% | 369 | -10% | -1% | 0 | - | - | 9% of 445 | +246999% |
| pass | 889 | 841 | -12% | -2% | 662 | -14% | -4% | 0 | - | - | 5% of 843 | +26% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 467 | 434 | -21% | -48% | 309 | -32% | -58% | 0 | - | - | 12% of 435 | +76% |
| yes | 891 | 852 | -2% | -0% | 722 | -4% | -1% | 0 | - | - | 4% of 853 | +126227% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 483 | 451 | -19% | -44% | 326 | -32% | -57% | 0 | - | - | 15% of 453 | +77% |
| yes | 875 | 835 | -2% | -0% | 705 | -3% | -1% | 0 | - | - | 2% of 835 | +129269% |
