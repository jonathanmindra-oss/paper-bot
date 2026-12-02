# Coin tracker

Updated 2026-12-02 13:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2783 (each once, at first sight)
- Scam filter: 1934 pass, 849 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 348 | 336 | -16% | -26% | 311 | -42% | -56% | 203 | -52% | -68% | 32% of 338 | +62% |
| jup_trend | 1454 | 1446 | -7% | -0% | 1414 | -10% | -2% | 1125 | -9% | -1% | 7% of 1446 | +64471% |
| soltracker | 1063 | 1036 | -14% | -47% | 951 | -5% | -58% | 657 | -38% | -63% | 12% of 1036 | +137% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2783 | 2738 | -10% | -3% | 2602 | -10% | -12% | 1938 | -22% | -15% | 11% of 2740 | +35091% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 849 | 835 | -3% | -0% | 792 | -16% | -3% | 634 | -18% | -3% | 14% of 835 | +115121% |
| pass | 1934 | 1903 | -12% | -6% | 1810 | -8% | -20% | 1304 | -24% | -27% | 10% of 1905 | +72% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1318 | 1283 | -16% | -48% | 1181 | -14% | -60% | 809 | -43% | -65% | 14% of 1284 | +123% |
| yes | 1465 | 1455 | -4% | -0% | 1421 | -7% | -1% | 1129 | -8% | -0% | 8% of 1456 | +64153% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1329 | 1292 | -13% | -43% | 1188 | -11% | -57% | 813 | -41% | -63% | 16% of 1294 | +122% |
| yes | 1454 | 1446 | -7% | -0% | 1414 | -10% | -2% | 1125 | -9% | -1% | 7% of 1446 | +64471% |
