# Coin tracker

Updated 2026-12-02 18:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2946 (each once, at first sight)
- Scam filter: 2053 pass, 893 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 388 | 374 | -3% | -30% | 334 | -42% | -56% | 233 | -47% | -66% | 33% of 378 | +71% |
| jup_trend | 1496 | 1490 | -7% | -0% | 1445 | -10% | -2% | 1207 | -11% | -1% | 8% of 1490 | +63089% |
| soltracker | 1151 | 1133 | -9% | -47% | 1021 | -8% | -58% | 750 | -38% | -62% | 12% of 1133 | +131% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2946 | 2908 | -8% | -3% | 2721 | -12% | -13% | 2131 | -23% | -18% | 12% of 2912 | +33560% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 893 | 885 | +2% | -1% | 832 | -17% | -3% | 680 | -17% | -4% | 15% of 885 | +109590% |
| pass | 2053 | 2023 | -13% | -7% | 1889 | -9% | -21% | 1451 | -26% | -30% | 11% of 2027 | +73% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1433 | 1408 | -11% | -48% | 1266 | -16% | -60% | 924 | -41% | -64% | 14% of 1409 | +121% |
| yes | 1513 | 1500 | -6% | -0% | 1455 | -8% | -1% | 1207 | -9% | -1% | 10% of 1503 | +62655% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1450 | 1418 | -9% | -44% | 1276 | -13% | -57% | 924 | -39% | -62% | 16% of 1422 | +120% |
| yes | 1496 | 1490 | -7% | -0% | 1445 | -10% | -2% | 1207 | -11% | -1% | 8% of 1490 | +63089% |
