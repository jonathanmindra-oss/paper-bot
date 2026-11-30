# Coin tracker

Updated 2026-11-30 23:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1491 (each once, at first sight)
- Scam filter: 990 pass, 501 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 131 | 128 | -27% | -29% | 95 | -46% | -51% | 0 | - | - | 28% of 130 | +47% |
| jup_trend | 929 | 914 | -3% | -0% | 788 | -4% | -1% | 0 | - | - | 3% of 914 | +115656% |
| soltracker | 466 | 442 | -19% | -43% | 338 | -34% | -59% | 0 | - | - | 11% of 442 | +74% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1491 | 1449 | -10% | -1% | 1206 | -15% | -3% | 0 | - | - | 7% of 1451 | +75593% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 501 | 491 | -1% | -0% | 417 | -11% | -1% | 0 | - | - | 10% of 491 | +218571% |
| pass | 990 | 958 | -14% | -2% | 789 | -17% | -6% | 0 | - | - | 6% of 960 | +27% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 557 | 529 | -23% | -45% | 401 | -36% | -60% | 0 | - | - | 12% of 530 | +71% |
| yes | 934 | 920 | -2% | -0% | 805 | -5% | -1% | 0 | - | - | 4% of 921 | +113214% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 562 | 535 | -20% | -40% | 418 | -36% | -59% | 0 | - | - | 15% of 537 | +69% |
| yes | 929 | 914 | -3% | -0% | 788 | -4% | -1% | 0 | - | - | 3% of 914 | +115656% |
