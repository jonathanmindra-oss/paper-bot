# Coin tracker

Updated 2026-12-02 13:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2771 (each once, at first sight)
- Scam filter: 1926 pass, 845 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 346 | 335 | -16% | -26% | 311 | -42% | -56% | 203 | -52% | -68% | 32% of 337 | +62% |
| jup_trend | 1454 | 1446 | -7% | -0% | 1413 | -10% | -2% | 1124 | -9% | -1% | 7% of 1446 | +64516% |
| soltracker | 1052 | 1036 | -14% | -47% | 951 | -5% | -58% | 657 | -38% | -63% | 12% of 1036 | +137% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2771 | 2737 | -10% | -3% | 2601 | -10% | -12% | 1937 | -22% | -15% | 11% of 2739 | +35105% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 845 | 835 | -3% | -0% | 792 | -16% | -3% | 634 | -18% | -3% | 14% of 835 | +115121% |
| pass | 1926 | 1902 | -12% | -6% | 1809 | -8% | -20% | 1303 | -24% | -27% | 10% of 1904 | +73% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1306 | 1282 | -16% | -48% | 1181 | -14% | -60% | 809 | -43% | -65% | 14% of 1283 | +123% |
| yes | 1465 | 1455 | -4% | -0% | 1420 | -7% | -1% | 1128 | -8% | -0% | 8% of 1456 | +64199% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1317 | 1291 | -13% | -43% | 1188 | -11% | -57% | 813 | -41% | -63% | 16% of 1293 | +122% |
| yes | 1454 | 1446 | -7% | -0% | 1413 | -10% | -2% | 1124 | -9% | -1% | 7% of 1446 | +64516% |
