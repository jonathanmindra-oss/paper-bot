# Coin tracker

Updated 2026-12-02 14:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2793 (each once, at first sight)
- Scam filter: 1942 pass, 851 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 352 | 343 | -15% | -25% | 316 | -42% | -56% | 206 | -52% | -68% | 32% of 345 | +62% |
| jup_trend | 1457 | 1452 | -7% | -0% | 1418 | -10% | -2% | 1141 | -9% | -1% | 7% of 1452 | +64290% |
| soltracker | 1067 | 1052 | -14% | -47% | 956 | -5% | -58% | 672 | -39% | -62% | 12% of 1052 | +136% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2793 | 2766 | -10% | -3% | 2616 | -10% | -12% | 1970 | -22% | -16% | 11% of 2768 | +34904% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 851 | 845 | -4% | -0% | 797 | -16% | -3% | 638 | -18% | -4% | 14% of 845 | +114399% |
| pass | 1942 | 1921 | -12% | -6% | 1819 | -8% | -20% | 1332 | -25% | -27% | 10% of 1923 | +73% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1325 | 1303 | -16% | -48% | 1188 | -14% | -60% | 825 | -43% | -64% | 14% of 1304 | +122% |
| yes | 1468 | 1463 | -5% | -0% | 1428 | -8% | -1% | 1145 | -8% | -1% | 9% of 1464 | +63840% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1336 | 1314 | -13% | -44% | 1198 | -11% | -57% | 829 | -41% | -63% | 16% of 1316 | +122% |
| yes | 1457 | 1452 | -7% | -0% | 1418 | -10% | -2% | 1141 | -9% | -1% | 7% of 1452 | +64290% |
