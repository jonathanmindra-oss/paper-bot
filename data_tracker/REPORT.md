# Coin tracker

Updated 2026-12-02 13:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2784 (each once, at first sight)
- Scam filter: 1935 pass, 849 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 349 | 337 | -16% | -26% | 311 | -42% | -56% | 203 | -52% | -68% | 32% of 339 | +62% |
| jup_trend | 1454 | 1446 | -7% | -0% | 1415 | -10% | -2% | 1126 | -9% | -1% | 7% of 1446 | +64425% |
| soltracker | 1063 | 1036 | -14% | -47% | 951 | -5% | -58% | 664 | -39% | -62% | 12% of 1036 | +137% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2784 | 2739 | -10% | -3% | 2603 | -10% | -12% | 1946 | -22% | -16% | 11% of 2741 | +35078% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 849 | 836 | -3% | -0% | 793 | -16% | -3% | 634 | -18% | -3% | 14% of 836 | +114976% |
| pass | 1935 | 1903 | -12% | -6% | 1810 | -8% | -20% | 1312 | -25% | -27% | 10% of 1905 | +72% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1318 | 1283 | -16% | -48% | 1181 | -14% | -60% | 816 | -43% | -64% | 14% of 1284 | +123% |
| yes | 1466 | 1456 | -4% | -0% | 1422 | -7% | -1% | 1130 | -8% | -0% | 9% of 1457 | +64108% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1330 | 1293 | -13% | -43% | 1188 | -11% | -57% | 820 | -41% | -63% | 16% of 1295 | +122% |
| yes | 1454 | 1446 | -7% | -0% | 1415 | -10% | -2% | 1126 | -9% | -1% | 7% of 1446 | +64425% |
