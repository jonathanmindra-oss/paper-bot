# Coin tracker

Updated 2026-12-02 14:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2792 (each once, at first sight)
- Scam filter: 1941 pass, 851 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 351 | 342 | -16% | -26% | 315 | -42% | -56% | 205 | -52% | -68% | 32% of 344 | +62% |
| jup_trend | 1457 | 1451 | -7% | -0% | 1417 | -10% | -2% | 1138 | -9% | -1% | 7% of 1451 | +64335% |
| soltracker | 1067 | 1052 | -14% | -47% | 956 | -5% | -58% | 664 | -39% | -62% | 12% of 1052 | +136% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2792 | 2764 | -10% | -3% | 2614 | -10% | -12% | 1959 | -22% | -15% | 11% of 2766 | +34931% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 851 | 845 | -4% | -0% | 796 | -16% | -3% | 637 | -18% | -4% | 14% of 845 | +114543% |
| pass | 1941 | 1919 | -13% | -6% | 1818 | -8% | -20% | 1322 | -24% | -27% | 10% of 1921 | +73% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1324 | 1302 | -16% | -48% | 1188 | -14% | -60% | 817 | -43% | -64% | 14% of 1303 | +122% |
| yes | 1468 | 1462 | -4% | -0% | 1426 | -8% | -1% | 1142 | -8% | -1% | 9% of 1463 | +63929% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1335 | 1313 | -13% | -44% | 1197 | -11% | -57% | 821 | -41% | -63% | 16% of 1315 | +122% |
| yes | 1457 | 1451 | -7% | -0% | 1417 | -10% | -2% | 1138 | -9% | -1% | 7% of 1451 | +64335% |
