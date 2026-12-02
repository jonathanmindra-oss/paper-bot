# Coin tracker

Updated 2026-12-02 20:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3058 (each once, at first sight)
- Scam filter: 2137 pass, 921 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 400 | 390 | -4% | -30% | 351 | -43% | -57% | 257 | -44% | -66% | 33% of 394 | +71% |
| jup_trend | 1531 | 1516 | -8% | -0% | 1464 | -11% | -2% | 1248 | -12% | -1% | 8% of 1516 | +62270% |
| soltracker | 1219 | 1192 | -9% | -48% | 1079 | -10% | -58% | 796 | -37% | -62% | 12% of 1192 | +129% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3058 | 3006 | -8% | -4% | 2809 | -13% | -15% | 2238 | -23% | -20% | 12% of 3010 | +32511% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 921 | 908 | +2% | -1% | 855 | -18% | -3% | 704 | -16% | -5% | 15% of 908 | +106643% |
| pass | 2137 | 2098 | -13% | -8% | 1954 | -10% | -23% | 1534 | -26% | -33% | 11% of 2102 | +73% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1515 | 1480 | -11% | -49% | 1337 | -17% | -60% | 989 | -40% | -64% | 15% of 1481 | +119% |
| yes | 1543 | 1526 | -6% | -0% | 1472 | -9% | -1% | 1249 | -10% | -1% | 10% of 1529 | +61932% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1527 | 1490 | -9% | -45% | 1345 | -15% | -57% | 990 | -37% | -61% | 17% of 1494 | +119% |
| yes | 1531 | 1516 | -8% | -0% | 1464 | -11% | -2% | 1248 | -12% | -1% | 8% of 1516 | +62270% |
