# Coin tracker

Updated 2026-12-02 17:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2941 (each once, at first sight)
- Scam filter: 2050 pass, 891 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 385 | 370 | -3% | -30% | 330 | -42% | -56% | 229 | -51% | -68% | 33% of 374 | +60% |
| jup_trend | 1494 | 1488 | -7% | -0% | 1443 | -10% | -2% | 1200 | -11% | -1% | 8% of 1488 | +63176% |
| soltracker | 1151 | 1133 | -9% | -47% | 1021 | -8% | -58% | 740 | -38% | -62% | 12% of 1133 | +131% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2941 | 2902 | -8% | -3% | 2715 | -12% | -13% | 2110 | -23% | -18% | 12% of 2906 | +33633% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 891 | 883 | +2% | -1% | 829 | -17% | -3% | 675 | -18% | -4% | 14% of 883 | +109986% |
| pass | 2050 | 2019 | -13% | -7% | 1886 | -9% | -21% | 1435 | -26% | -30% | 11% of 2023 | +71% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1432 | 1404 | -11% | -48% | 1263 | -15% | -60% | 909 | -42% | -64% | 14% of 1405 | +118% |
| yes | 1509 | 1498 | -5% | -0% | 1452 | -8% | -1% | 1201 | -9% | -1% | 10% of 1501 | +62785% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1447 | 1414 | -9% | -44% | 1272 | -13% | -57% | 910 | -40% | -62% | 16% of 1418 | +118% |
| yes | 1494 | 1488 | -7% | -0% | 1443 | -10% | -2% | 1200 | -11% | -1% | 8% of 1488 | +63176% |
