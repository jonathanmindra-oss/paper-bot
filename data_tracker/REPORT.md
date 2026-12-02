# Coin tracker

Updated 2026-12-02 18:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2962 (each once, at first sight)
- Scam filter: 2066 pass, 896 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 388 | 375 | -3% | -30% | 335 | -42% | -55% | 234 | -47% | -66% | 33% of 379 | +71% |
| jup_trend | 1498 | 1490 | -7% | -0% | 1445 | -10% | -2% | 1212 | -11% | -1% | 8% of 1490 | +63089% |
| soltracker | 1166 | 1140 | -10% | -47% | 1021 | -8% | -58% | 750 | -38% | -62% | 12% of 1140 | +131% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2962 | 2916 | -8% | -3% | 2722 | -12% | -13% | 2137 | -23% | -19% | 12% of 2920 | +33548% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 896 | 887 | +2% | -1% | 833 | -17% | -3% | 683 | -17% | -4% | 15% of 887 | +109458% |
| pass | 2066 | 2029 | -13% | -7% | 1889 | -9% | -21% | 1454 | -26% | -30% | 11% of 2033 | +73% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1447 | 1415 | -11% | -48% | 1267 | -16% | -60% | 925 | -41% | -64% | 14% of 1416 | +121% |
| yes | 1515 | 1501 | -6% | -0% | 1455 | -8% | -1% | 1212 | -9% | -1% | 10% of 1504 | +62655% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1464 | 1426 | -10% | -44% | 1277 | -13% | -57% | 925 | -39% | -62% | 16% of 1430 | +120% |
| yes | 1498 | 1490 | -7% | -0% | 1445 | -10% | -2% | 1212 | -11% | -1% | 8% of 1490 | +63089% |
